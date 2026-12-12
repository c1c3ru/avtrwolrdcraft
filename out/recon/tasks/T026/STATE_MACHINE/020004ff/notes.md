# Notas — T026/STATE_MACHINE/020004ff (sub-lote 18 do lote 4, T026)

Máquina: `<GetDataFromServer>d__16`, typedef 1277, token `0x020004ff`,
dono `PazuCore.PazuCoreAddressables.AFC.CR.AFCCRCloudRequestHandler`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (860 bytes, SHA `ff69c19856ed…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **215/215 endereços alcançáveis, 35/35 calls, arestas taken idênticas (20/20, strict; RET 0x1d3e8c4 separado)** ao `census.json` (SHA `3a1279bc5286…`). Janela `0x1d3e58c..0x1d3e8e8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Sem instruções fora do conjunto alcançável, sem `br`, sem jump table: censo == desassembly.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d3e638`, `cmp #1` → estado 1 (`0x1d3e674`), `cbnz -> 0x1d3e8b0` (qualquer outro estado → `false`). Só existem os estados 0 e 1 (sem `cmp #2`). Guarda lazy-init de 11 classes antes do despacho (`0x1d3e5b4-0x1d3e62c`, byte `[x19,#0x3b0]`).

   - Estado 0 (`0x1d3e64c`): `state=-1`; se `_isGettingDataInProgress` (+0x60) já for 1 → `false` imediato, sem yield e sem limpar a flag (T2); se `_waitForUserSpecificData` (+0x32) for 0 → corpo direto (T3); se for 1 → bloco de espera (T4).

   - Bloco de espera (`0x1d3e67c`): lê duas flags de prontidão através do static `[0x41ae000+0xf98]` (helper `0x1b8885c` quando a primeira é 0); se a segunda for 0 → yield null, estado 1 (T5); se não → corpo (T6). Estado 1 entra no mesmo bloco (`0x1d3e674`).

   - Corpo (`0x1d3e6d4`): duas alocações da mesma classe (a primeira descartada, a segunda vira o dicionário); Add incondicional de int 18 encaixotado; Add de largura/altura da tela se `_sendScreenDimensions`; Add da lista de jogos instalados se `_sendInstalledGamesList` (T6).

   - Envio (`0x1d3e82c`): delegate de callback (plausivelmente `b__16_0`, não provado) + `SendOperation(_op, dictionary, delegate, 1, null)` em `0x1d3e8ac`; `return false` (T7).

   - Sumidouro (T8): 5 `cbz` → `BL 0x1b88980` em `0x1d3e8e4` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 12–39; getters com hint `//Length: 8` nas linhas 15, 21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__16` nas linhas 6–40 (3 campos: `<>4__this` +0x20), factory `GetDataFromServer` nas linhas 74–75 com `[IteratorStateMachine]`; callback `b__16_0` na linha 72; `_op` na linha 45 (+0x28), `_sendScreenDimensions` na linha 47 (+0x30), `_sendInstalledGamesList` na linha 49 (+0x31), `_waitForUserSpecificData` na linha 51 (+0x32), `_isGettingDataInProgress` na linha 64 (+0x60).

4. **Fila (rev 2124, `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 215 instr. (censo), 860 B, arestas, 35 calls (censo) | `census.json` + `census.bin` | `3a1279bc5286…` / `ff69c19856ed…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c692a3cf29d1…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `0b92cc83779e…` |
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

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos nulos.
- **U2** — Helpers sem metadados 0x28f8fa8, 0x28f9d50, 0x28802a0, 0x1b8885c, 0x1b88864, identidades das 14 classes do lazy-init e o static do bloco de espera com suas flags.
- **U3** — Semântica do scheduler Unity do yield null e do StartCoroutine.
- **U4** — Corpos de `Screen.get_width/get_height`, `GetInstalledGames`, `SendOperation` e do callback `b__16_0`; em particular o que limpa `_isGettingDataInProgress`.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b88864 (boxing-consistente).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento. Dispose NÃO pode ser afirmado como noop aqui. O que limpa `_isGettingDataInProgress` é desconhecido.
- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado; T025 parcial; T022/T023 não examinados nesta rodada.
- **U10** — Identidades dos statics: o slot compartilhado [0x41b4000+0xad0], as 4 chaves do dicionário, o int 18 encaixotado e os dois singletons.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- `_isGettingDataInProgress` é setado em 1 no estado 0 e **nunca limpo** na janela medida: se nada o limpar fora da janela, uma segunda entrada em `GetDataFromServer` no mesmo handler retorna `false` de imediato (T2).
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, HEAD `91983211`).
