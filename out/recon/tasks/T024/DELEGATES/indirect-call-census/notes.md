# T024/DELEGATES/indirect-call-census — notas

Veredito proposto: **accept**. 0 divergências.

## Método

Script: `child4_delegates_census.py` (capstone 5.0.7, sem detail mode).
Insumos verificados: `libil2cpp.so` SHA
`b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`,
`global-metadata.dat` SHA
`1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`,
`metadata_methods.jsonl` SHA
`7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb`.

1. **Varredura exata** — o padrão de 16 bytes do idioma LoadScene
   (`ldr x9, [x8, #0x18]; ldr x0, [x8, #0x40]; ldr x1, [x8, #0x28];
   blr x9`, bytes `090d40f9 002140f9 011540f9 20013fd6`) foi buscado por
   palavra exata alinhada a 4 B em todos os segmentos LOAD executáveis.
   Cada hit foi re-verificado por disassembly (capstone): os 4 bytes
   precisam decodificar exatamente como as 4 instruções.
2. **Método dono** — maior `vaddr` de início de método ≤ site, em
   `metadata_methods.jsonl`; checado contra `method-extents.jsonl`
   (35.830 métodos) quando disponível.
3. **Origem do registrador-base (x8)** — desmontagem para frente do
   início do método dono até o hit; última escrita real em x8, por
   classe: field-load / register-move / address-computation /
   call-result / parameter-or-entry / other-write / unknown.
4. **Varredura generalizada** — mesma estrutura com qualquer Xb (0..30)
   e qualquer Xt (0..30, Xt ≠ Xb): word0 = `0xF9400C00 | (Xb<<5) | Xt`,
   word1 = `0xF9402000 | (Xb<<5)`, word2 = `0xF9401400 | (Xb<<5) | 1`,
   word3 = `0xD63F0000 | (Xt<<5)`.

## Resultados

- Varredura exata: **467 hits, igual ao esperado (467)**; os 3 BLRs
  LoadScene (0x2072b70/0x2072ba0/0x2072bd0) estão no conjunto;
  **467/467 confirmados por disassembly**.
- Varredura generalizada: **505 hits** (467 exatos + 38 com outros
  registradores), 10 pares (Xb, Xt) distintos: x8/x9 467, x20/x8 10,
  x9/x8 9, x19/x8 6, x21/x8 4, x24/x8 4, x10/x8 2, x23/x8 1, x25/x8 1,
  x1/x8 1. Os 38 extras usam sempre x8 como registrador-base e outro
  registrador como alvo — o idioma é o mesmo, só o alvo muda.
- Métodos donos distintos: **282**. Maiores: sem dono 85,
  `PazuCore.LocalizationManager..ctor` 25,
  `Unity.Burst.BurstCompilerOptions.Clone` 5, iTween Apply* 4 cada,
  `UnityEngine.TextSelectingUtilities.SelectToPosition` 4.
  Por imagem: Assembly-CSharp 260, UnityEngine.IMGUIModule 55,
  UnityEngine.UIElementsModule 10, Newtonsoft.Json 9, System 9,
  resto ≤ 6 cada; 85 sem dono (imagem nula).
- Origem da base (x8): **field-load 379, other-write 3, unknown 85**
  (os 85 sem método dono). Os 3 other-write são spill reloads
  (`ldr x8, [sp, #...]`): 0x1d379a8
  (`PazuCoreAddressables.AFC.AFCGlobalEventCaller.TryCallEvent`),
  0x34dbbbc e 0x34dbdc4 (`Spine.Atlas..ctor`). Nenhum caso de
  register-move, address-computation, call-result ou
  parameter-or-entry: em todos os 382 hits com dono, o delegate já
  estava carregado de um campo antes do hit (o `cbz x8` guarda de nulo
  que precede o idioma é leitura, não escrita — ver abaixo).
- Extents: 235 hits dentro da extensão conhecida do dono; **232 sem
  extensão conhecida** — 207 em imagens sem arquivo de extents
  (todas exceto Assembly-CSharp) e 25 em Assembly-CSharp (métodos fora
  do `method-extents.jsonl`). Nenhum hit fora da extensão do dono.

## Correção de bug durante a execução (registrado, não escondido)

A primeira versão do classificador de base-origin testava apenas se o
primeiro operando da instrução era x8 — e contava como "escrita"
instruções que apenas **leem** x8 (`cbz`/`cbnz`/`tbz`/`tbnz`/`cmp`/
`str`...). Resultado: 382/467 classificados como "other-write", todos
com detalhe `cbz x8, #...` — o guarda de nulo que precede o idioma.
O censo em si (467 hits, donos, disassembly) estava correto; só a
coluna de origem estava errada.

Tentativas de correção:
1. `capstone regs_write` — **vazio mesmo com `detail=True`** neste
   build (verificado diretamente: `adrp`/`ldr`/`cbz` todos com
   `regs_write == []`); os operandos com `access` funcionam, mas
   disassemblar ~467 métodos com `detail=True` estourou a memória
   **duas vezes** (OOM kill ~333/467 hits, exit 137).
2. **Solução adotada: detecção de escrita por texto**, sem detail
   mode — `written_regs()` com allowlist de mnemônicos cujo primeiro
   operando é destino (ldr/ldp/mov/adrp/add/...; ldp/ldxp escrevem
   também o segundo operando; bl/blr escrevem x0/x30), excluindo de
   propósito os mnemônicos de leitura (cbz/cbnz/tbz/tbnz/cmp/cmn/tst/
   str/stp/stur/b/br/ret). A re-execução completa passou em 285 s,
   exit 0. A classificação parcial da tentativa com operandos
   (334 hits: field-load 248) concorda com o resultado final.

## Limites / unknowns

- O alvo de cada site é desconhecido estaticamente: a instância de
  delegate só existe em runtime. Os 3 sites LoadScene são o modelo
  provado do idioma, não a resolução dos alvos.
  (`T024/indirect_call_targets_runtime_only`)
- Os rótulos de campo delegate+0x18/+0x40/+0x28 (invoke_impl /
  m_target / method) seguem como candidatos, não confirmados
  independentemente contra os headers deste build.
  (`T024/delegate_field_names_unconfirmed`)
- 85 hits sem método dono no índice: o índice de métodos cobre 120.743
  métodos, mas há regiões executáveis sem start conhecido (código
  nativo fora dos métodos IL2CPP gerados e/ou lacunas do índice).
- 232 hits sem extensão conhecida: a classificação de dono usa o
  próximo start como fim nesses casos; o hit estar dentro do dono é
  verificado só quando há extent.
- `T024/t022_inventory_incomplete`, `T024/t023_unreconciled`,
  `T024/runtime_validation_absent`.

## Artefatos

- `child4_delegates_census.py` — script (corrigido; ver seção acima)
- `indirect_call_census.jsonl` — 467 linhas (1 por hit exato)
- `generalized_scan.jsonl` — 505 linhas (1 por hit generalizado)
- `result.json` — veredito accept, contagens
