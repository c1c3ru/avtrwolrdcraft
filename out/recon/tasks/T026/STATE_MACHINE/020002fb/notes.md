# Notas — T026/STATE_MACHINE/020002fb (sub-lote 16 do lote 4, T026)

Máquina: `<Start>d__27`, typedef 761, token `0x020002fb`,
dono `PazuCore.Analytics.AnalyticsManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (496 bytes, SHA `be74f7a04119cab5ffbb9825b94b3e8ba47bfb95042b04da8ea1a0ca88310d45`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (124 instruções lineares). Cruzamento com o censo: **124/124 endereços alcançáveis, 21/21 calls, arestas taken idênticas (17/17, strict; o único RET em `0x1cdf47c` é contado separadamente, nunca como taken)** ao `census.json` (SHA `d79199fbbf1a833eb07697270a619e26880d54654e1c2f91e6c859ccf9e00867`). Janela `0x1cdf294..0x1cdf484`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Esta máquina NÃO tem jump table: o conjunto alcançável do censo é a janela inteira; o despacho é uma cadeia explícita de `cmp` (`cmp #2` / `b.eq` → estado 2; `cmp #1` / `b.eq` → estado 1; `cbnz` → fora-de-faixa; estado 0 cai através).**

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Estado 0 (`0x1cdf310`): `state=-1`; `ResetTimer` no `_aliveTracker` (`BL 0x1cdcd88`, `0x1cdf324`); `Time.get_time` (`BL 0x3cd1aec`, `0x1cdf334`) gravado em `_idleTracker+0x20` (float) com byte zero em `+0x24`; sem yield próprio — salta para o corpo do estado 1.

   - Estado 1 (`0x1cdf364`): `state=-1`; `CanUseCloud` (`BL 0x1cdcc60`, `0x1cdf384`); se falso → yield null, próximo estado 1; se verdadeiro → `SetDeviceCloudDiagnosticsData` (`BL 0x1cdac00`, `0x1cdf394`), resolve o predicado (cache ou `0x2b2b114`, identidade não provada) e yield de um `WaitUntil` (`BL 0x3cd1334`, `0x1cdf434`), próximo estado 2.

   - Estado 2 (`0x1cdf344`): `state=-1`; `SendNextEventBatch` (`BL 0x1cdb9f4`, `0x1cdf358`, `w1 = 0`); `return false` (conclusão).

   - Sumidouro: 5 `cbz` → `BL 0x1b88980` em `0x1cdf480` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__27` na linha 52 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20; linhas 54-56), factory `Start` nas linhas 220-221 com `[IteratorStateMachine]`; os campos usados pelo corpo do estado 0 são nomeados na mesma .cs: `_aliveTracker` +0x48 (linha 99) e `_idleTracker` +0x50 (linha 100).

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado. SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, 4.436.886 bytes.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 124 instr. (censo), 496 B, arestas, 21 calls (censo) | `census.json` + `census.bin` | `d79199fb…` / `be74f7a0…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `aa0f661d…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `claim.json` |
| Identidades dos 6 callees nomeados (verbatim) | `census.json` `metadata_targets` | `d79199fb…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas (124/124, 21/21, 17/17); offsets Cpp2IL == uso no MoveNext. Não há jump table nem corpos inalcançáveis nesta janela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper `0x1b88980` (sumidouro de falha de nulo) — semântica exata nos caminhos de nulo desta máquina (5 sites).

- **U2** — O helper de guarda `0x1b8885c` e as identidades das 5 classes inicializadas por `0x1b886e8`; também a identidade e o propósito do alvo bruto `0x2b2b114` e do predicado que ele (ou o slot cacheado) fornece ao `WaitUntil`.

- **U3** — Semântica do scheduler Unity do `yield return null`, do yield `WaitUntil` e do `Start` — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees: `ResetTimer`, `Time.get_time`, `CanUseCloud`, `SetDeviceCloudDiagnosticsData`, `SendNextEventBatch`, `WaitUntil..ctor` e o alvo bruto `0x2b2b114`.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b886e8` (lazy class init), `0x1b8885c` (guarda pré-chamada), `0x1b88970` (alocação) e `0x1b88694` (write barrier).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como noop aqui.

- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que `get_Current` retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e campos dos trackers: quais classes os 5 slots lazy-init nomeiam; o que a flag `[x0,#0xe0]` é; o que os campos de `_idleTracker` em `+0x20` (float) e `+0x24` (byte) significam; o que o slot cacheado do predicado e os slots do delegate são no layout da classe estática.

- **U11** — Cobertura global async/evento/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
