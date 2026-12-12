# Notas — T026/STATE_MACHINE/0200045b (sub-lote 18 do lote 4, T026)

Máquina: `<UpdateCatalog>d__2`, typedef 1113, token `0x0200045b`,
dono `PazuCore.PazuCoreAddressables.AddressablesUtils`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1224 bytes, SHA `b5933d0ade96…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **255/255 endereços alcançáveis, 45/45 calls, arestas taken idênticas (23/23, strict; RET 0x1d2a3e4 separado)** ao `census.json` (SHA `610f746fde5d…`). Janela `0x1d2a120..0x1d2a5e8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. O desassembly linear decodifica 306 instruções; as 51 fora do conjunto alcançável são o bloco B morto (T8).

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d2a1d4`, `cmp #2` → estado 2 (`0x1d2a3e8`), `cmp #1` → estado 1 (`0x1d2a348`), `cbnz -> 0x1d2a3d0` (qualquer outro estado → `false`). Guarda lazy-init de 11 classes antes do despacho (`0x1d2a148-0x1d2a1c0`, byte `[x20,#0x2c1]`).

   - Estado 0 (`0x1d2a1ec`): `state=-1`; aloca `<>8__1` (+0x28); `<isError>5__2` (+0x30) = 0; `SystemLog` em `0x1d2a234`; `CheckForCatalogUpdates` em `0x1d2a268` (w0=1); se `isError` → conclusão; senão aloca `List<String>` em `<>8__1+0x10` (catalogsToUpdate), constrói o delegate `b__0` e o registra no handle (helper `0x306abb4` em `0x1d2a304`); `Current` = resultado do helper `0x1b88864`, `state=1`, `return true`.

   - Estado 1 (`0x1d2a348`): `state=-1`; null-checks em `<>8__1` e na lista; `count <= 0` → conclusão; `UpdateCatalogs` em `0x1d2a39c` (lista, w1=1); se `isError` → conclusão; senão `Current` = resultado do helper `0x1b88864`, `state=2`, `return true`.

   - Estado 2 (`0x1d2a3e8`): `state=-1`; `onFinish` não-nulo → invoca via `blr` em `0x1d2a3cc` e `return false`; nulo → `return false`. Não há segundo yield.

   - Conclusão (T5): `onFinish` via `blr` em `0x1d2a3cc`, `return false`; `Current` nunca é limpo.

   - Sumidouro + bloco A (T7): 3 `cbz` → `BL 0x1b88980` em `0x1d2a440`; o fallthrough após ele entra no bloco A (`0x1d2a44c`), que checa o status da operação: bit de erro → `<isError>5__2`=1, `SystemLogError(Concat(...))` e salto para a checagem de `isError` do estado 1 (`0x1d2a3b0`); sem erro → caminho alternativo e cauda compartilhada (`0x1d2a5dc`, `bl 0x1c4d150`, `bl 0x1914dc0`, fim da janela). A entrada em tempo de execução do bloco A depende do helper `0x1b88980` retornar (U1).

   - Bloco B (T8): duplicata quase idêntica do bloco A (`0x1d2a518..0x1d2a5d0`), **estruturalmente inalcançável** — código morto; suas 12 calls não entram nas contagens do contrato.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 149–176; getters com hint `//Length: 8` nas linhas 152/158 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__2` nas linhas 141–178 (5 campos: `onFinish` +0x20, `<>8__1` +0x28, `<isError>5__2` +0x30), factory `UpdateCatalog` nas linhas 197–198 com `[IteratorStateMachine]`; display class `<>c__DisplayClass2_0` (linhas 6–14: `catalogsToUpdate` +0x10, `b__0` linha 12).

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 255 instr. (censo), 1224 B, arestas, 45 calls (censo) | `census.json` + `census.bin` | `610f746fde5d…` / `b5933d0ade96…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `8005453168de…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `53f14307b694…` |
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

- **Censo é subconjunto do desassembly**: o censo reporta 255 instruções alcançáveis; o desassembly linear decodifica 306 no mesmo `.bin` de 1224 bytes. As 51 extras são o bloco B morto (`0x1d2a448` e `0x1d2a50c..0x1d2a5d0`). Todo endereço/call/aresta do censo está no desassembly (255/255, 45/45, 23/23, RET `0x1d2a3e4`) — limitação de alcançabilidade estrutural do censo, não contradição.
- **Bloco B duplicado e inalcançável**: duplicata do bloco A terminando em `b 0x1d2a27c` (checagem de `isError` do estado 0); entrada única `0x1d2a448` é o slot de fallthrough do `b` incondicional em `0x1d2a444`. Suas 12 calls estão fora das contagens do contrato.
- **Entrada do bloco A condicional**: o bloco A só executa em tempo de execução se o helper de falha nula `0x1b88980` retornar após o `bl` em `0x1d2a440` — comportamento desconhecido (U1). O bloco é medido estaticamente, não certificado como caminho vivo.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos, e portanto se o bloco A (T7) chega a executar em tempo de execução.
- **U2** — Alvos sem metadados (ctor da List, ctor do delegate, registro do Completed, helper de yield 0x1b88864, helpers do bloco A/cauda) e o guard 0x1b8885c, mais as identidades das 11 classes do lazy-init.
- **U3** — Semântica do scheduler Unity dos yields e do StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (SystemLog, SystemLogError, CheckForCatalogUpdates, UpdateCatalogs, String.Concat, alvo do delegate onFinish, alvo do invoke do bloco A) e do callback b__0; em particular o que seta `<isError>5__2`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b886fc e 0x1b88dac.
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics e significado da .rodata 0x3f99d88: mensagens de log, receptor de CheckForCatalogUpdates/UpdateCatalogs, statics de yield/delegate/bloco A.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
