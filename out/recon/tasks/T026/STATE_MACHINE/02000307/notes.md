# Notas — T026/STATE_MACHINE/02000307 (sub-lote 16 do lote 4, T026)

Máquina: `<TrackAlive>d__4`, typedef 773, token `0x02000307`,
dono `PazuCore.Analytics.Internal.AnalyticsAliveTracker`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (192 bytes, SHA `20b7239ee12a1f3cae9a2c0f36c495be9844569475782208e7dbbd18e5e6f5e2`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (48 instruções lineares). Cruzamento com o censo: **48/48 endereços alcançáveis, 7/7 calls, arestas taken idênticas (6/6, strict; o único RET em `0x1ce0108` é contado separadamente, nunca como taken)** ao `census.json` (SHA `a1964ef9b1ada8c57174c51d28fddb47092a263cae61c2ff791108a2c90c6ef6`). Janela `0x1ce0050..0x1ce0110`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Esta máquina NÃO tem jump table: o conjunto alcançável do censo é a janela inteira; o despacho é uma cadeia explícita de `cmp` (`cmp #1` / `b.eq` → estado 1; `cbnz` → fora-de-faixa; estado 0 cai através).**

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Estado 0 (`0x1ce008c`): `state=-1`; cria `WaitForSeconds(180.0f)` — `mov w8,#0x43340000` + `fmov s0,w8` em `0x1ce00a4-0x1ce00a8` (literal medido, 180.0f), `BL 0x3cd11cc` em `0x1ce00b4`; guarda em `<wait>5__2` (+0x28) com write barrier; yield do mesmo objeto, próximo estado 1.

   - Estado 1 (`0x1ce00cc`): `state=-1`; `SaveCurrentTime` (`BL 0x1cdfcf0`, `0x1ce00dc`); yield do **mesmo** objeto `<wait>5__2`, próximo estado 1 — a máquina entra em loop infinito: a cada 180 segundos `SaveCurrentTime` roda e o mesmo `WaitForSeconds` é devolvido. Não há caminho de auto-término.

   - Sumidouro: 1 `cbz` (`<>4__this` nulo, `0x1ce00d8`) → `BL 0x1b88980` em `0x1ce010c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__4` na linha 20 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<wait>5__2` +0x28; linhas 22-25), factory `TrackAlive` nas linhas 71-72 com `[IteratorStateMachine]`; `SaveCurrentTime` declarada na linha 69, com dois lambdas gerados pelo compilador (`<SaveCurrentTime>b__0`/`b__1`, linhas 13 e 15) em `<>c__DisplayClass5_0`.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado. SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, 4.436.886 bytes.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 48 instr. (censo), 192 B, arestas, 7 calls (censo) | `census.json` + `census.bin` | `a1964ef9…` / `20b7239e…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `fd707833…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `claim.json` |
| Identidades dos 2 callees nomeados (verbatim) | `census.json` `metadata_targets` | `a1964ef9…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas (48/48, 7/7, 6/6); offsets Cpp2IL == uso no MoveNext. Não há jump table nem corpos inalcançáveis nesta janela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper `0x1b88980` (sumidouro de falha de nulo) — semântica exata no caminho de nulo desta máquina (1 site).

- **U2** — A identidade da classe inicializada por `0x1b886e8` (slot `0x41ac000+0xf80`). O helper de guarda `0x1b8885c` NÃO é usado nesta máquina.

- **U3** — Semântica do scheduler Unity do yield `WaitForSeconds` e do `TrackAlive` — sem duração de espera medida além da constante 180.0f; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees: o que `WaitForSeconds..ctor` armazena para 180.0f e o que `SaveCurrentTime` salva, onde, e o que seus dois lambdas (`b__0`/`b__1`) fazem.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b886e8` (lazy class init), `0x1b88970` (alocação) e `0x1b88694` (write barrier).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como noop aqui. Esta máquina nunca termina sozinha (o estado 1 entra em loop infinito devolvendo o mesmo `WaitForSeconds`), então o término via host é o único fim.

- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que `get_Current` retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas: qual classe o slot lazy-init nomeia. A duração do `WaitForSeconds` (180.0f) FOI medida (`mov w8,#0x43340000`; `fmov s0,w8` em `0x1ce00a4-0x1ce00a8`) — o que o período de 180 segundos significa para o alive tracker é desconhecido (U4/U7).

- **U11** — Cobertura global async/evento/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
