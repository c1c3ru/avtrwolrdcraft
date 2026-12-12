# Notas — T026/STATE_MACHINE/0200042a (sub-lote 17 do lote 4, T026)

Máquina: `<InvisibleCheck>d__17`, typedef 1064, token `0x0200042a`,
dono `PazuCore.AF.Feed.FeedTextureComponent`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (128 bytes, SHA `cfd2802db6ef414d3a340018330ad5c218f252239e6e93784e04d7f068410ba3`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **32/32 endereços alcançáveis, 3/3 calls, arestas taken idênticas (7/7)** ao `census.json` (SHA `ce7b1002f81f7ac0c0d1a2a982911df675aafe161d1d21c5bbe54c3496d5f871`). Janela `0x1d1b788..0x1d1b808`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Um único `ret` em `0x1d1b800`.

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `<>4__this` (+0x20) é carregado em `x0` em `0x1d1b794` antes do despacho; `ldr state` em `0x1d1b78c`, `cmp #1` → estado 1 (`0x1d1b7b4`), `cbnz -> 0x1d1b7f8` (qualquer outro estado → `false`). Nenhum guarda lazy-init ocorre nesta janela (ausência medida: nenhum `0x1b886e8`).

   - Estado 0 (`0x1d1b7a4`): `state=-1`; `<loopsCounter>5__2` (+0x28) = 0; junta o yield compartilhado em `0x1d1b7d0`.

   - Estado 1 (`0x1d1b7b4`): `state=-1`; contador++ (`0x1d1b7c0`), compara com o literal 2 (`0x1d1b7c4`), grava de volta (`0x1d1b7c8`); `b.ge -> 0x1d1b7f0` se contador >= 2, senão cai no yield.

   - Yield (`0x1d1b7d0`): null-check de `<>4__this`; `Current` = `WaitForSeconds` pré-construído de `<>4__this+0x58` (`_invisbileCheckWaitInterval`, owner.cs line 52) em `0x1d1b7d8` (write barrier em `0x1d1b7e0`); `state=1` em `0x1d1b7e8`; `return true`. Nenhum objeto novo é alocado neste caminho.

   - Liberação (`0x1d1b7f0`, contador >= 2): null-check de `<>4__this`; `ReleaseTexture()` em `0x1d1b7f4`; `return false` — terminal. Contagem: exatamente 2 yields precedem a conclusão (1ª chamada yield, 2ª chamada yield com contador 0→1, 3ª chamada libera com contador 1→2).

   - Sumidouro: 2 `cbz` → `BL 0x1b88980` em `0x1d1b804` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 26, 31, 34, 37, 40).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__17` nas linhas 6–42 (4 campos, incluindo `<loopsCounter>5__2` +0x28 na linha 11); campo `_invisbileCheckWaitInterval` (WaitForSeconds, offset 0x58) na linha 52; const `INVISIBLE_CHECK_INTERVAL = 1` na linha 44 — NÃO é o limite usado pela comparação (`cmp #2`, literal); factory `InvisibleCheck` nas linhas 56–57 com `[IteratorStateMachine]`; `ReleaseTexture` declarado na linha 69.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 32 instr. (censo), 128 B, arestas, 3 calls (censo) | `census.json` + `census.bin` | `ce7b1002…` / `cfd2802d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `4ca8e002…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `4ecb4371…` |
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

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext. Observação (não é divergência): o limite do loop é o literal 2 no desassembly, enquanto a const `INVISIBLE_CHECK_INTERVAL = 1` (owner.cs line 44) existe na classe dona — o valor 1 não é o limite usado pela comparação `cmp #2`; seu uso, se houver, é em outro lugar e não foi medido aqui.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de null desta máquina.

- **U2** — Nenhum alvo de chamada sem metadados nesta janela; nenhum class-init guard (0x1b886e8) nem pre-call guard (0x1b8885c) ocorre aqui — ausência medida.

- **U3** — Semântica do scheduler Unity (`yield return WaitForSeconds`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpo do callee gerenciado `ReleaseTexture` e a construção/duração do `WaitForSeconds` pré-construído; em particular o que `ReleaseTexture` libera e quanto dura o intervalo de espera.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos do helper: 0x1b88694 (write barrier). Nenhum 0x1b886e8 nem 0x1b88970 ocorre nesta janela.

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como um único RET aqui. O contador de loops e o WaitForSeconds pré-construído ficam no lugar em todos os caminhos de saída; se algo os limpa é desconhecido.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Nenhum static lido nesta janela; a duração do WaitForSeconds foi fixada num local de construção não medido.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.
