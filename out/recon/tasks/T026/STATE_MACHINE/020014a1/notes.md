# Notas — T026/STATE_MACHINE/020014a1 (filho 2/20 do sub-lote 8)

Máquina: `<EnterRailFromRailDropArea>d__62`, typedef 5279, token `0x020014a1`,
dono `PWC.Level.LevelSkateboardItemHandlerBase`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (10.665 bytes, SHA
     `049b9fb8b82f5c29e74f8430eb8a2943fb5fbd274f27f1b34a0d3ee504c56919`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (164 bytes, SHA
     `51e6471b67a2529a4871c4fe1b1499914c3e3ef81ed5becda3dcfba37146e14d`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (12.098 bytes, SHA
     `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d`) —
     mesmo arquivo dos filhos 020014a2–020014a6 (mesmo dono).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `35def57d65feacb1ee42f55b07f346187d581baf41e1804ed159e129758c9729`).
   Cruzamento com o censo (ver `crosscheck.json`, SHA
   `858a2c7e3c3a7992381d381bfedfe0dfd15ad9df86b5298b0c6bd6337c57efb0`):
   **41/41 endereços alcançáveis, 6/6 calls, 4/4 taken edges idênticos**.
   Janela `0x22539fc..0x2253aa0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T7** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x2253a04`, `cmp #1`, `b.eq 0x2253a88`
     (estado 1), `cbnz -> 0x2253a90` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x2253a24` antes de qualquer chamada;
     `<>4__this` nulo → helper `0x1b88980` (`0x2253a9c`, última instrução do
     window); dispatch virtual por `BLR` em `0x2253a3c` (slot `[vtable,#0x208]`,
     operando `[vtable,#0x210]`); `ExitFromRampDropAreaIfNeeded`
     (`0x2253a44`); factory `EnterRamp` (`0x2253a58`, filho irmão 020014a2)
     com `position` (`+0x28`, Vector2, `ldp s0,s1` em `0x2253a4c`) e float em
     `0xb2fdfc`; `StartCoroutine` (`0x2253a68`); yield: `Current` = a
     Coroutine retornada (`0x2253a74`), write barrier (`0x2253a78`),
     `state=1`, `return true`.
   - Estado 1 (`0x2253a88`): `state=-1`, `return false` imediato — máquina
     de **um único yield**: o próximo MoveNext após o yield já completa.
4. **Cpp2IL** — `LevelSkateboardItemHandlerBase.cs` (12.098 bytes, SHA
   `c641094f…`): classe `d__62` nas linhas 6–40 (4 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`, `position` Vector2
   `+0x28`); `get_Current` com `Length: 8` (linhas 16 e 22, só hint);
   factory `EnterRailFromRailDropArea(Vector2 position)` com
   `[IteratorStateMachine]` (linhas 335–336).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 41 instr., 164 B, arestas, 6 calls | `census.json` + `.bin` | `049b9fb8…` / `51e6471b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `35def57d…` (capstone 5.0.7) |
| Cross-check 41/41, 6/6, 4/4 | `crosscheck.json` | `858a2c7e…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c641094f…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente. Ressalva: o
float em `0xb2fdfc` é o mesmo endereço do literal 0.1f medido no piloto, mas
o valor **não foi relido nesta rodada** (libil2cpp.so ausente) — registrado
como medição prévia, não como fato desta rodada (U10).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (null de `<>4__this`). Mesmo endereço do
  piloto; última instrução do window.
- **U3** — semântica do scheduler Unity (yield de uma Coroutine = espera
  aninhada, StartCoroutine, parada, destruição do host).
- **U4** — alvo/efeitos do dispatch virtual `BLR 0x2253a3c`.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos do helper de runtime (`0x1b88694` write barrier).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do literal float em `0xb2fdfc` (citado do piloto).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera aninhada, parada e destruição do host vivem fora deste recorte.
- Cross-check digno de nota: este MoveNext chama a factory `EnterRamp`
  (filho 020014a2, mesmo sub-lote) — a revisão pode querer conferir os dois
  contratos juntos. O `Current` do yield é a Coroutine do `EnterRamp`, não
  null nem um `WaitForSeconds`.
