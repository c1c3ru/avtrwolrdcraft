# Notas — T026/STATE_MACHINE/02001076 (sub-lote 19 do lote 4, T026)

Máquina: `<Start>d__9`, typedef 4212, token `0x02001076`,
dono `PWC.Multiplayer.HomeScene.HomeMPUIButtonsSection`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (204 bytes, SHA `{BIN_SHA[:12]}…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **51/51 endereços alcançáveis, 5/5 calls, arestas taken idênticas (10/10, strict; RET 0x20e47dc separado)** ao `census.json` (SHA `{CENSUS_JSON_SHA[:12]}…`). Janela `0x20e4718..0x20e47e4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x20e4720`, `cmp #2`, `b.hs 0x20e47d0` (estado unsigned >= 2, incluindo -1 → `false`). Estados 0 e 1 **compartilham o mesmo caminho** — o despacho não os distingue; ambos reavaliam `IsDataReady()` a cada MoveNext (o `while (!IsDataReady()) yield return null;`).

   - Não pronto (T2): `PWCRemoteConfigManager.IsDataReady()` em `0x20e4740`; falso → `Current = null` em `0x20e479c` (write barrier em `0x20e47a8`), `state = 1` em `0x20e47b0`, `return true`. Loop sem limite: enquanto não ficar pronto, um yield null por frame.

   - Pronto (T3): guarda one-time-init (byte `[0x44fc000+0x665]`, `BL 0x1b886e8` em `0x20e475c` com class pointer de `[0x41c7000+0xa18]`); cadeia de statics resolvida (`[0x41c7000+0xa18]` → `[x8]` → `[x8,#0xb8]` → `[x8,#8]`); nulo → sumidouro (T5). Campo `+0x20` carregado em `0x20e4780`; nulo → `w1 = 0` (T4). Senão, byte em `+0x10` lido em `0x20e4788`, `w1 = (byte != 0)` em `0x20e4790`.

   - SetActive + término (T4): null checks em `this` (`0x20e4794`, `0x20e47bc`) e em `_mainButton` (`0x20e47c4`) → sumidouro (T5); `GameObject.SetActive(_mainButton, w1)` em `0x20e47cc`; `return false` (terminal).

   - Sumidouro (T5): 4 sites → `BL 0x1b88980` em `0x20e47e0` (última instrução da janela); efeitos desconhecidos (U1).

   - Epílogo compartilhado (`0x20e47d0-0x20e47dc`): `true` só no caminho T2; `false` em T1/T4; único RET em `0x20e47dc`.

   - Detalhe medido: no caminho pronto, `x19` é sobrescrito com a base `adrp 0x44fc000` em `0x20e4748` (deixa de apontar para a máquina); o caminho de yield só é alcançável antes dessa sobrescrita. O epílogo restaura `x19`/`x20` da pilha.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 20–55; cada getter precedido por um atributo `[DebuggerHidden]`).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__9` nas linhas 20–55 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20), factory `Start` nas linhas 96–97 com `[IteratorStateMachine]`; `_mainButton` +0x30 na linha 62 (o alvo do `SetActive`); `IsGameLatestBuild` na linha 76 — existe no dono, mas **não é chamado** nesta janela, então nenhuma ligação com o byte `+0x10` é provada.

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

6. **file_offset** — MoveNext `0x20e0718` = vaddr `0x20e4718` menos 0x4000, delta pinado pelos metadata_targets DO PRÓPRIO filho: `IsDataReady` vaddr `0x20b4918` → file_offset `0x20b0918` (call em `0x20e4740`); `SetActive` `0x3ccad98` → `0x3cc6d98` (`0x20e47cc`). Não copiado de irmão; não provado por ELF header (libil2cpp.so ausente).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 51 instr. (censo), 204 B, arestas, 5 calls (censo) | `census.json` + `census.bin` | `{CENSUS_JSON_SHA[:12]}…` / `{BIN_SHA[:12]}…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `{ASM_SHA[:12]}…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `{OWNER_SHA[:12]}…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, lido nesta rodada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `{SPEC_SHA[:12]}…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos (4 sites).
- **U2** — Identidades da cadeia de statics: a classe do slot `0xa18`, o objeto no fim da cadeia, o objeto em `+0x20` e o byte em `+0x10` que vira o flag do `SetActive`. Nenhuma ligação provada com `IsGameLatestBuild()`.
- **U3** — Semântica do scheduler Unity do yield null (um frame) e do StartCoroutine.
- **U4** — Corpos de `IsDataReady` e `SetActive`; identidades exatas dos campos `+0x20` e `+0x10`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui. O loop de yield é ilimitado: se `IsDataReady()` nunca ficar verdadeiro, só uma parada externa termina a coroutine.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidade do static: o slot [0x41c7000+0xa18] lido como class pointer e, dereferenciado, como raiz da cadeia.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- O loop de espera é ilimitado (sem timeout/contador): só `IsDataReady()` verdadeiro ou uma parada externa terminam a coroutine.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
