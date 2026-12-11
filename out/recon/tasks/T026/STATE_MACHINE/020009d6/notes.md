# Notas — T026/STATE_MACHINE/020009d6 (sub-lote 4, filho 2/20)

Máquina: `<MoveProjection>d__11`, typedef 2516, token `0x020009d6`,
dono `Game.Level.LevelWallProjectionsDayCareHandler`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada** — via raw.githubusercontent.com, um
   download por vez:
   - `census.json` (SHA
     `7f6dae77528d71cb162e8934bd06d6bbb967801837c6f7ab49f47cedf34ee082` ==
     spec) — 64 instruções alcançáveis, janela MoveNext
     `0x1ed0e98..0x1ed0f98` (256 bytes), `bounded_flow_only`.
   - `movenext.bin` (256 bytes, SHA
     `f7d72be89a6b50f99a2055ee43d16ffb6dfd9ebe6589c0e32366d7f588e82cfb` ==
     `inspection.sha256` do censo).
   - `owner.cs` — `LevelWallProjectionsDayCareHandler.cs` (2.194 bytes, SHA
     `92548e08038e4925590e5341ec056f96c77c0cdee5155db155846b078c8563fc`).
2. **Desassembly independente de MoveNext** — o `.bin` verificado foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `6db5d2ebb9ebd98e386af927de5a1bcaee1e19ad28de65e68f8ec398e9f1a5f3`).
   Cruzamento com o censo: **64/64 endereços alcançáveis, 8/8 calls,
   7/7 taken edges** com alvo (+1 aresta RET com alvo nulo, o `ret` do
   epílogo em `0x1ed0f90`). `complete_body_proven=false`,
   `exception_edges_recovered=false`. Não há backward branch: nenhum loop
   no `MoveNext` medido.
3. **Estrutura medida do MoveNext** (transições T0–T5 no `result.json`):
   - Despacho em `0x1ed0ec8`: `cmp #2, b.hs 0x1ed0f7c` — estados 0 **e** 1
     caem no **mesmo corpo** (`0x1ed0ed4`); estado >= 2 (unsigned, inclui
     -1) → `return false`. Não há bloco de retomada separado.
   - Corpo compartilhado: `state=-1`; `<>4__this` nulo → sumidouro;
     `_isActive` (`[<>4__this+0x38]`, owner.cs linha 50) == 0 → `return
     false`; senão `s8 = [projection+0x78]`, chamada `0x3cd1b3c`
     (`x0=xzr`), `s0 = s0 * literal(0xb30000+0x54)` (valor **não lido**),
     `[projection+0x78] = s8 + s0`; chamada `0x2327f08` (x0=projection,
     w1=0, w2=0, w3=1, w4=0, x5=xzr); segunda chamada `0x3cd1b3c` cujo
     retorno de 128 bits é copiado `v0->v8` (`0x1ed0f48`) e **nunca lido**
     depois na janela (observado, não interpretado); **novo**
     `WaitForSeconds` alocado e construído (`0x3cd11cc`) com
     `s0 = s8 * literal` (valor pré-incremento) → `Current`, write
     barrier, `state=1`, `return true`.
   - Sumidouro de erro `0x1ed0f94`: `bl 0x1b88980` — são os **últimos 4
     bytes da janela** (não há continuação in-window mesmo que o helper
     retorne). **3 arestas** de guarda-nula — contadas do censo.
4. **Cpp2IL** — `owner.cs`: classe `d__11` linhas 6–36 (4 campos:
   `<>1__state +0x10`, `<>2__current +0x18`, `projection +0x20`,
   `<>4__this +0x28`); factory `MoveProjection(Flat3DPlane)` linhas 67–68,
   **privada**, com `[IteratorStateMachine]`; `_isActive +0x38` (linha 50).
   Corpos de método são stubs vazios.
5. **Chamadas** — 8 sites BL, 0 BLR: `0x3cd1b3c` ×2, `0x2327f08` ×1,
   `0x3cd11cc` (WaitForSeconds .ctor) ×1, helpers `0x1b886e8` ×1,
   `0x1b88970` ×1, `0x1b88694` ×1, `0x1b88980` ×1. Os 3 alvos gerenciados
   estão **sem identidade resolvida** (metadata 404 — U4).

## O que NÃO foi medido (e não foi inventado)

- **Factory, .ctor, Dispose, get_Current (×2), Reset**: só os nomes existem
  em `owner.cs`. Nenhum `.bin`/`.asm.txt` nem SHA de janela; **não existe**
  arquivo de produtor anterior para esta máquina. Nenhuma afirmação de
  corpo (Dispose NÃO é afirmado como `RET` único; Reset NÃO é afirmado
  como throw) — U8.
- **Alvos das 3 chamadas gerenciadas** (U4), **literal float**
  (`0xb30000+0x54`, U10), **semântica do retorno de `0x3cd1b3c`**
  (a cópia `v0->v8` sem uso posterior, U10), **scheduler** do
  `WaitForSeconds` (U3), **helper** `0x1b88980` (U1), **dependências
  T022–T025** (U9).
- `field_index`/`token` dos 4 campos: `null` — metadata ausente (404); só
  nome + offset (do `.cs`).
- Não há guarda de limite (`b.hs` para sumidouro) nesta janela — registrado
  como U2 com o conteúdo explícito de "não observado", sem inventar helper.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 64 instr., 256 B, arestas, 8 calls | `census.json` + `movenext.bin` | `7f6dae77…` / `f7d72be8…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `6db5d2eb…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `92548e08…` |
| Spec do filho (batch 4) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas, sem conteúdo copiado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente (SHA não registrado no trecho da
spec lido) e não foram usados.

## Divergências encontradas

Nenhuma — não existe contrato anterior para esta máquina com que divergir.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (nulo); sumidouro nos últimos 4 bytes da
  janela, sem continuação observável.
- **U2** — sem guarda de limite observada nesta janela (registrado como
  não-observado, não como helper).
- **U3** — scheduler Unity do `WaitForSeconds`; sem duração medida.
- **U4** — 3 alvos gerenciados sem identidade (metadata 404); inclui as
  duas chamadas `0x3cd1b3c` e a `0x2327f08`.
- **U5** — regiões de exceção / corpos completos (`complete_body_proven=false`).
- **U6** — internos dos helpers de runtime (contagens recontadas).
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose não
  medido.
- **U8** — factory/ctor/Dispose/Current/Reset além dos nomes; sem vaddr,
  token ou SHA de janela.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e
  T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — literal float (`0xb30000+0x54`) não lido; semântica do retorno
  de `0x3cd1b3c` (cópia `v0->v8` sem uso) não interpretada.
- **U11** — cobertura global: 1 de 449 máquinas.

## Ressalvas para a revisão

- Este é o **primeiro contrato** desta máquina; não há revisão independente
  registrada nem contrato anterior. O done depende de revisão independente.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
- Enquanto `_isActive` permanecer diferente de zero, cada `MoveNext`
  avança o float e rende um `WaitForSeconds` novo — não há limite temporal
  medido; a parada depende de `_isActive` virar 0 ou de parada externa /
  destruição do host (U7).
- Detalhe de honestidade: o `WaitForSeconds` desta máquina é alocado **de
  novo a cada yield** (diferente do filho piloto, que alocava uma vez e
  reutilizava) — medido nos sites `0x1ed0f50`/`0x1ed0f60` dentro do corpo
  compartilhado.

## Correção aplicada em 2026-12-11 (após o filho 020009f5)

Releitura do `census.json` revelou que os `metadata_targets` do censo
resolvem **os 3 alvos gerenciados (4 sites)** — o contrato original
afirmava, errado, que nenhum alvo se resolvia e que a identidade do
`.ctor` de `WaitForSeconds` era só um rótulo de convenção do piloto.
Corrigido: U4 e `dependency_effects` reescritos com as identidades
resolvidas (token/mdi): `UnityEngine.Time.get_deltaTime 0x3cd1b3c`
(`0x06000819`, mdi 87153), `Flat3D.Flat3DPlane.Apply 0x2327f08`
(`0x06000ae5`, mdi 2788), `UnityEngine.WaitForSeconds..ctor 0x3cd11cc`
(`0x060007e5`, mdi 87101). `result.json` regenerado a partir do
`child.json` corrigido e revalidado (cruzamento inalterado: 64/64, 8/8,
7/7 +1 RET); os `metadata_targets` já estavam no `result.json` desde a
primeira entrega (o `build_contract.py` os copia do censo) — só a prosa
estava errada. Nenhuma outra afirmação do contrato muda. As linhas
anteriores destas notas que dizem "sem identidade resolvida" ficam
substituídas por esta seção.
