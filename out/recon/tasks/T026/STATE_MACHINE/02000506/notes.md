# Notas — T026/STATE_MACHINE/02000506 (sub-lote 18 do lote 4, T026)

Máquina: `<WaitForResponseData>d__5`, typedef 1284, token `0x02000506`,
dono `PazuCore.PazuCoreAddressables.AFC.CR.AFCCRWaitForResponseData`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (192 bytes, SHA `fc41cdcf829b…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **48/48 endereços alcançáveis, 6/6 calls, arestas taken idênticas (7/7, strict; RET 0x1d3f348 separado)** ao `census.json` (SHA `18561cdb5ccf…`). Janela `0x1d3f290..0x1d3f350`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d3f2c4`, `cmp #2`, `b.hs -> 0x1d3f31c` (estado >= 2 unsigned, incluindo -1 → `false`). **Estados 0 e 1 executam o MESMO corpo** (não há `cmp #1`/`b.eq` que os distinga). Guarda lazy-init de 1 classe antes do despacho (`0x1d3f2b4`, byte `[x20,#0x3b8]`).

   - Poll (`0x1d3f2d0`): `state=-1`; `TryGetResponseData(_cloudResponseKey, out [sp,#8])` em `0x1d3f304`; se `false` → yield null, estado 1 (T4); se `true` → conclusão (T3). O Dictionary de saída **nunca é lido** na janela — só o bool é usado.

   - Conclusão (`0x1d3f30c`): `_onResponseDataAvailable?.Invoke()` em `0x1d3f318` (null pula o Invoke, sem ir ao sumidouro); `return false`.

   - Sumidouro (T5): 1 `cbz` (`this` null, `0x1d3f2dc`) → `BL 0x1b88980` em `0x1d3f34c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 12–39; getters com hint `//Length: 8` nas linhas 15, 21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__5` nas linhas 6–40 (3 campos: `<>4__this` +0x20), factory `WaitForResponseData` nas linhas 55–56 com `[IteratorStateMachine]`; `_cloudResponseKey` na linha 44 (+0x28), `_onResponseDataAvailable` na linha 46 (+0x30), `_coroutine` na linha 47 (+0x38, nunca tocado na janela).

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 48 instr. (censo), 192 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `18561cdb5ccf…` / `fc41cdcf829b…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `30853ab248a8…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `039c5d87c2c3…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata no caminho nulo.
- **U2** — Helper sem metadados 0x1b8885c, identidade da classe do lazy-init e o static [0x41b1000+0x358] com sua flag de prontidão.
- **U3** — Semântica do scheduler Unity do yield null e do StartCoroutine.
- **U4** — Corpos de `TryGetResponseData` e `UnityEvent.Invoke`; em particular o que disponibiliza os dados e se o dado esperado é o `_allResponsesData` do filho irmão 020004ff (plausível, não provado).
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui. `_coroutine` (+0x38) nunca é tocado na janela.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: o slot compartilhado [0x41b1000+0x358] e sua flag de prontidão.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- Estados 0 e 1 executam o mesmo corpo de poll; o yield só existe quando `TryGetResponseData` retorna `false`.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
