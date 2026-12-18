# Notas — T026/STATE_MACHINE/02000483 (sub-lote 18 do lote 4, T026)

Máquina: `<GetProductInfo>d__5`, typedef 1153, token `0x02000483`,
dono `PazuCore.PazuCoreAddressables.AFC.AFCPriceText`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**PENDING CANDIDATE** — o despacho do estado 1 usa uma jump table em `0xb55903` (4 bytes, counter 0–3) que está em
`libil2cpp.so`, fora do repo e fora do `.bin` do censo. O mapeamento counter → string de loading é desconhecido (U1);
o contrato abaixo certifica o conjunto de efeitos e a estrutura completa em nível de instrução, mas NÃO o mapeamento.
A revisão independente decide done vs pending.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1572 bytes, SHA `3191f3905a82…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **378/378 endereços alcançáveis, 67/67 calls, arestas taken idênticas (36/36, strict; RET 0x1d342d4 separado)** ao `census.json` (SHA `10ddd1100b29…`). Janela `0x1d33cb8..0x1d342dc`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O desassembly linear decodifica 393 instruções; as 15 fora do conjunto alcançável são os 4 corpos de case da jump table e o bloco de junção (T8). Há um `br x10` em `0x1d33e3c` (aresta BR do censo, alvo nulo).

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d33d80`, `cmp #2` → estado 2 (`0x1d33e08`), `cmp #1` → estado 1 (`0x1d33e14`), `cbnz -> 0x1d342bc` (qualquer outro estado → `false`). Guarda lazy-init de 13 classes antes do despacho (`0x1d33ce4-0x1d33d74`, byte `[x19,#0x325]`).

   - Estado 0 (`0x1d33da4`): `state=-1`; `IsFreeTrialAvailable` → `GetIOSSubscriptionProductName` → `<productName>5__2`; `get_IsEditor`: se true → bloco de trial (T7, terminal, sem yield); se false, `GetProductLocalPrice` + `IsNullOrWhiteSpace`: preço existe → salva + trial (T7, terminal); preço nulo → monta texto original/loading/counter=0/showLoadingDots=!IsAndroid, caminho PlayerPrefs só no Android, cria `WaitForSeconds` (duração .rodata `0xb30110`, valor desconhecido) e cai na checagem compartilhada (T5).

   - Estado 1 (`0x1d33e14`): `state=-1`; counter → jump table `0xb55903` (`br x10` em `0x1d33e3c`) ou atualização do counter se > 3; counter = (counter+1) mod 4; checagem compartilhada (T5). O mapeamento counter → string é desconhecido (U1).

   - Estado 2 (`0x1d33e08`): `state=-1`; re-checagem compartilhada (T5), sem trabalho próprio.

   - Checagem compartilhada (T5, `0x1d33ffc`): `this` nulo ou `[this+0x40]` nulo → `false`; preço nulo + loading dots → reconstrói o texto e yield estado 1; preço nulo sem dots → yield estado 2; preço existe → limpa campos, salva o preço e bloco de trial (T7) → `false`.

   - Yields (T6): `Current` = `waitForPrice`, `state=1` (`0x1d340ec-0x1d34100`) ou `state=2` (`0x1d341f8-0x1d34214`), `return true`.

   - Bloco de trial (T7, `0x1d34160`): dias de trial (ou 7 padrão) salvos no PlayerPrefs, texto atualizado, `return false`.

   - Corpos de case (T8): 4 corpos decodificados linearmente (`0x1d33e40`, `0x1d33fac`, `0x1d33fb8`, `0x1d33fc4`), cada um carrega um static e junta em `0x1d33fcc` (`loadingString`); o mapeamento é desconhecido.

   - Sumidouro (T9): 10 `cbz` → `BL 0x1b88980` em `0x1d342d8` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 18–45; getters com hint `//Length: 8` nas linhas 21, 27 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__5` nas linhas 6–46 (9 campos: `<>4__this` +0x20, `<productName>5__2` +0x28, `<originalLocalizedText>5__3` +0x30, `<loadingString>5__4` +0x38, `<counter>5__5` +0x40, `<showLoadingDots>5__6` +0x44, `<waitForPrice>5__7` +0x48), factory `GetProductInfo` nas linhas 62–63 com `[IteratorStateMachine]`; consts `LAST_LOCAL_PRICE`/`LAST_TRIAL_PERIOD` nas linhas 49–50.

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 378 instr. (censo), 1572 B, arestas, 67 calls (censo) | `census.json` + `census.bin` | `10ddd1100b29…` / `3191f3905a82…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `5296fe147340…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `0bc72f0a383d…` |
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

- **Censo é subconjunto do desassembly**: o censo reporta 378 instruções alcançáveis; o desassembly linear decodifica 393 no mesmo `.bin` de 1572 bytes. As 15 extras são os corpos de case da jump table e o bloco de junção (`0x1d33e40..0x1d33e48` e `0x1d33fac..0x1d33fd8`), alcançáveis só pelo `br x10` em `0x1d33e3c`. Todo endereço/call/aresta do censo está no desassembly (378/378, 67/67, 36/36, RET `0x1d342d4`, BR `0x1d33e3c`) — limitação de alcançabilidade do censo, não contradição.
- **Jump table ilegível**: a tabela em `0xb55903` (4 bytes, counter 0–3) não está no repo nem no `.bin`; o mapeamento counter → string de loading é desconhecido (U1). Filho marcado como pending candidate; ver `pending_candidate`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Jump-table mapping (counter 0–3 → static de loading) E semântica do helper 0x1b88980 (null-failure sink). O mapeamento é o unknown bloqueador (pending candidate).
- **U2** — Guard 0x1b8885c, identidades das 13 classes do lazy-init e os 4 alvos virtuais dos `blr` (vtable+0x198 x3, vtable+0x168 x1).
- **U3** — Semântica do scheduler Unity dos yields `WaitForSeconds` e do StartCoroutine.
- **U4** — Corpos dos callees gerenciados (free-trial, produto, preço, trial, `WaitForSeconds..ctor`) e dos 4 alvos virtuais dos `blr`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics e significado da .rodata: duração do `WaitForSeconds` (`0xb30110`), chaves do PlayerPrefs (LAST_LOCAL_PRICE vs LAST_TRIAL_PERIOD), statics de Replace, 4 statics de loading e o campo `[this+0x40]` da classe base.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- Este filho é **pending candidate (U1, jump table)**: não marcar done só com este contrato; a revisão decide.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
