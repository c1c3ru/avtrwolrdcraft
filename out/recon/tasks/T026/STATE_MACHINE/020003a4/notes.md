# Notas — T026/STATE_MACHINE/020003a4 (sub-lote 17 do lote 4, T026)

Máquina: `<ShowGameSuggestions>d__26`, typedef 930, token `0x020003a4`,
dono `PazuCore.AF.MyGames.MyGamesSuggestions`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (164 bytes, SHA `669fba037b943ba08607f4ff74f19f80c13aad6837ff7103015c7e7be65d568d`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **41/41 endereços alcançáveis, 4/4 calls, arestas taken idênticas (6/6)** ao `census.json` (SHA `e4fc6d6e99920dc2bca9b8f145a28fc56a56807f4df42df2c99af39ce0f88242`). Janela `0x1cfb790..0x1cfb834`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T6** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cfb798`, `cmp #2`, `b.hs 0x1cfb804` (estado >= 2 unsigned, incluindo -1 → `false`). **Estados 0 e 1 caem no mesmo corpo** — o despacho não distingue primeira entrada de retomada; a máquina re-executa toda a checagem de dados a cada retomada.

   - Estados 0/1 (`0x1cfb7a4`): `state=-1`; flag lazy-init no estático `0x44fa000+0x16e`; class-init da classe do slot estático `0x41b2000+0x908` (helper `0x1b886e8` em `0x1cfb7c8`); cadeia GOT (`0x1cfb7d4-0x1cfb7e4`) carrega um objeto; nulo → sumidouro; campo `[obj,#0x78]` nulo → yield estado 1 (`Current=null`, `return true`); não-nulo → `ShowSimilarGames(this, [obj,#0x78])` em `0x1cfb800` e conclusão (`return false`).

   - Yield (`0x1cfb814`): `Current=null` (barreira em `0x1cfb820`), `state=1`, `return true` — `yield return null`: um frame, depois re-checa. Sem contador de tentativas e sem timeout na janela: se o campo ficar nulo, a máquina faz yield para sempre.

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1cfb830` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (MoveNext na linha 27; stubs nas linhas 25, 30, 33, 36, 39).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__26` nas linhas 6–41 (3 campos: `<>4__this` +0x20), factory `ShowGameSuggestions` nas linhas 102–103 com `[IteratorStateMachine]`; `ShowSimilarGames(MyGamesSuggestionsData)` na linha 105 (1 parâmetro, confere com o censo: token `0x06001767`, MDI 5990). Atenção: o campo +0x78 da própria `MyGamesSuggestions` é `_currentSelectButton` (GameOnDevice, linha 64), que NÃO casa com o tipo do parâmetro — logo o objeto GOT provavelmente NÃO é o singleton `MyGamesSuggestions` (U10, hipótese registrada, não provada).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 41 instr. (censo), 164 B, arestas, 4 calls (censo) | `census.json` + `census.bin` | `e4fc6d6e…` / `669fba03…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `ec4022f3…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `e940947a…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Alvo de chamada sem metadados (class-init helper 0x1b886e8 — qual classe ele inicializa) e a identidade do objeto GOT carregado em T2.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpo do callee gerenciado ShowSimilarGames e o produtor do campo +0x78 do objeto GOT — quem o escreve, quando, e o que acontece dentro de ShowSimilarGames (construção de UI, scroll, eventos).

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init) e 0x1b88694 (write barrier).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. A flag lazy-init e o estado GOT ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades e valores estáticos: a qual classe pertence o slot estático `0x41b2000+0x908`, o que é o objeto GOT, e qual campo é seu slot +0x78 (o candidato principal é um campo de dados de sugestões de um manager, NÃO provado; o campo +0x78 da própria MyGamesSuggestions é `_currentSelectButton`, que não casa com o tipo do argumento).

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
