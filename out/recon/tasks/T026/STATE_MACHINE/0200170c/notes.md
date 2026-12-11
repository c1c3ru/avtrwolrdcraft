# Notas — T026/STATE_MACHINE/0200170c (filho 20/20 do sub-lote 8)

Máquina: `<TryIrrigate>d__13`, typedef 5898, token `0x0200170c`,
dono `PWC.Level.LevelWateringCan`. Base: main HEAD `9491571f`, tasks.json
revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (44.917 bytes, SHA
     `1a5a9669c490497241e2669c7222f147379608eba248360ee932c853d3085a88`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (864 bytes, SHA
     `b067cf32006e6633cbbb19eb50ee475656a9a16abbe856b351aae2dd3ce79770`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.140 bytes, SHA
     `b1afb83e4c0ae7715b50a35971a33a363fc67a813c697c71557be588edd64937`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `f5054dfc32d0da768026639355e792bb5315c3996b456dedb9ae968ef1f34afc`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `6c703d682ebb55a4efa8491a9ad8a15605622f0c6bb9845f51d07034e72a56fe`): **216/216 endereços alcançáveis, 25/25 calls,
   35/35 taken edges idênticos**. Janela `0x2308d5c..0x23090bc`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`. **A maior janela do sub-lote**
   (216 instruções, 25 calls, 4 dispatches de interface).
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Quatro estados válidos (0, 1, 2, 3): despacho `sub #1; cmp #2; b.hs`
     → estados 1–3 compartilham um corpo; estado 0 tem corpo próprio no
     fim da janela; resto → `false`. Sem `StartCoroutine`.
   - Estado 0: `state=-1`; `_plants` vazio → `StopIrrigating` +
     `return false`; senão `WaitForSeconds(0.75)` (imediato medido) →
     yield, `state=1`.
   - Corpo compartilhado (estados 1–3): varre `_plants` de trás para
     frente (índice `Length-1` até 0); por planta, **quatro** chamadas de
     interface (slots base +4, +1, +2 e direto) com hooks multiplayer
     `OnPre`/`OnPostDataGeneratorRequired` entre a 1ª e a 2ª; a 3ª
     retorna um float (`s0`) que vira a duração da espera (`s8 = s0 > 0
     ? s0 : 0.75`); a planta é removida (helper `0x2cf1f90`) quando a 1ª
     ou a 2ª retorna false, ou a 4ª retorna true. Depois da varredura:
     `_plants` vazio → `StopIrrigating` + `return false`; senão
     `WaitForSeconds(s8)` → yield, `state=2`.
   - Nulls → helper `0x1b88980` (`0x23090b8`, última instrução); lista
     null no meio do loop → helper também (`0x2308fe8`).
4. **Cpp2IL** — `LevelWateringCan.cs` (2.140 bytes, SHA `b1afb83e…`):
   classe `d__13` nas linhas 6–41 (3 campos: `<>1__state` `+0x10`,
   `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current` com
   `Length: 8` (linhas 15 e 21, só hint); factory `TryIrrigate()` com
   `[IteratorStateMachine]` (linhas 75–76). Campo do dono usado:
   `_plants` `+0x378` (`List<ILevelPlant>`); método `StopIrrigating`
   (linha 73).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 216 instr., 864 B, arestas, 25 calls | `census.json` + `.bin` | `1a5a9669…` / `b067cf32…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f5054dfc32d0da768026639355e792bb5315c3996b456dedb9ae968ef1f34afc` (capstone 5.0.7) |
| Cross-check 216/216, 25/25, 35/35 | `crosscheck.json` | `6c703d682ebb55a4efa8491a9ad8a15605622f0c6bb9845f51d07034e72a56fe` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `b1afb83e…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para os campos usados (todos nomeados no `.cs`);
  quando `_plants` esvazia é estado de runtime.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — corpos de `StopIrrigating` e dos dois hooks multiplayer
  (sem bytes locais).
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×5, `0x1b88694`
  ×2, `0x1b88970` ×2).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helpers `0x2cf044c`, `0x2cf1f90`, `0x1b7ba44` (sem metadados).
- **U13** — nomes e listas de parâmetros dos **quatro** métodos de
  interface (`BLR`); semântica exata de remoção por planta.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: a duração da espera de cada passada vem do
  float retornado pela 3ª chamada de interface da planta de menor índice
  que chegou até ela (ou 0.75 s) — e a remoção depende de três resultados
  booleanos diferentes. A revisão deve resolver os quatro métodos de
  interface (U13) antes de qualquer afirmação sobre o que "irrigar"
  significa aqui.
