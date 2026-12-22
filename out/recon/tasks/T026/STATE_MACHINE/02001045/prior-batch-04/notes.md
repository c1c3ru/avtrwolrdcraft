# Notas — T026/STATE_MACHINE/02001045 (sub-lote 19 do lote 4, T026)

Máquina: `<JoinLobby>d__12`, typedef 4163, token `0x02001045`,
dono `PWC.Multiplayer.MPLobby`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.
Esta é uma máquina **async void** (`IAsyncStateMachine` com `AsyncVoidMethodBuilder`),
não uma coroutine `IEnumerator` nem uma máquina async Task: não há `Current`,
`yield`, `Dispose`, `Reset` e **não há Task para observar**; a conclusão é
entregue via helpers de `SetResult`/`SetException` no builder. Ela entra num
lobby por id (chamada de interface slot 8 com um `JoinLobbyByIdOptions` que
carrega `this._player`), guarda o lobby resultante em `_currentLobby`, loga o
resultado concatenado e completa.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1156 bytes, SHA `50b9c847…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`: **289 instruções** (`0x20d19e8..0x20d1e6c`), **59 calls, 49 arestas taken strict lineares, 1 RET** (`0x20d1d50`). Cruzamento com o censo: **269/269 endereços alcançáveis, 59/59 calls, 29/29 taken strict, RET idêntico** ao `census.json` (SHA `8582ef7a…`). Janela `0x20d19e8..0x20d1e6c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `can_accept_machine=false`. As 20 instruções a mais no desassembly linear são a tabela de branches `0x20d1d90–0x20d1ddc` (21 entradas de `b #0x20d1de0`); só a primeira entrada é alcançável no censo.

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho (T1): `state = [x19+0x0]`; 0 → resume A0 (`0x20d1b60`), outro → entrada (`0x20d1ab0`). A direção do `cbz` foi **re-medida** neste filho, não copiada de irmãos. Um único await nesta máquina. Doze guards de class-init.
   - Entrada (T2): `LobbyService.get_Instance` (com metadados) + alloc/`JoinLobbyByIdOptions..ctor` (com metadados, `this._player` em options+0x10) + loop de dispatch de interface (slot 8; não achado → helper `0x1b7ba44` com w2=8) + `BLR x8` → `Task<Lobby>` A0; trio de awaiter **sem metadados** (forma apenas, mesmos endereços do trio A1 do irmão 02001044); incompleto → suspende estado 0 (T3).
   - Resume A0 (T4): awaiter sai de `<>u__1`, limpo, estado -1, `GetResult` → lobby guardado em `this._currentLobby` (MPLobby+0x20, owner.cs linha 130 — escrita de campo **medida**). O store usa pré-índice com writeback, então `x20` avança para o endereço do campo `_currentLobby` e o bloco de log lê os campos do lobby através de `[x20]`.
   - Bloco de log (T5): array de 5 strings (alloc `0x1b887cc`, tamanho 5) com **bounds checks medidos** (comprimento em `[x21,#0x18]`, `cbz`/`b.ls` → sumidouro `0x1b88988`) e null checks (`cbz` → `0x1b88980`); elementos: 3 strings estáticas + 2 campos do lobby resultante (+0x30 e +0x10); `String.Concat` (com metadados) + `Debug.Log` (com metadados); estado -2 + `SetResult` (com metadados).
   - Exceção (T6): landing pad `0x20d1de0–0x20d1e68`, filtro `w1==1` + type check `0x1b88dac`; caminho `SetException` (com metadados) ou rethrow; a entrada no pad NÃO é provada (U1).
   - Sumidouros (T7/T8): 9 `cbz` → `BL 0x1b88980` (null); 5 bounds checks → `BL 0x1b88988` (bounds); efeitos desconhecidos (U1). Primeiro filho deste sub-lote com bounds checks medidos.
   - Epílogo (T9): único `RET` em `0x20d1d50`; `w0` não é setado no epílogo.

3. **Cpp2IL** — `owner.cs` (re-verificado): struct `d__12` nas linhas 113–126 (5 campos: `<>1__state` +0x0, `<>t__builder` +0x8 (`AsyncVoidMethodBuilder`), `lobby` +0x28 (parâmetro), `<>4__this` +0x30 (MPLobby), `<>u__1` +0x38 (`TaskAwaiter<Lobby>`); `MoveNext` linha 121, `SetStateMachine` linha 124); factory `JoinLobby` nas linhas 167–168 com `[AsyncStateMachine]` — método **público de instância async void** (`public void JoinLobby(Lobby lobby)`).

4. **File offset** — o delta 16384 foi fixado pelos `metadata_targets` **do próprio filho** (6 alvos, todos com vaddr − file_offset = 16384): `get_Instance` 0x3baa44c → 0x3ba644c, `JoinLobbyByIdOptions..ctor` 0x3baa2a4 → 0x3ba62a4, `String.Concat` 0x31e0104 → 0x31dc104, `Debug.Log` 0x3ca5578 → 0x3ca1578, `SetResult` 0x3284328 → 0x3280328, `SetException` 0x3284498 → 0x3280498. MoveNext: 0x20d19e8 − 16384 = 0x20cd9e8.

5. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

6. **Scheduler** — `inputs/t026_scheduler.json`: identidades dos wrappers Start/StopCoroutine como conhecidos-porém-externos; **não se aplicam** a esta máquina async void. O chamador de `JoinLobby` **não** foi medido (U3).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 269 instr. (censo), 1156 B, 29 taken, 59 calls, 1 RET; 289 instr. lineares | `census.json` + `census.bin` | `8582ef7a…` / `50b9c847…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `8c732f79…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `20ab9eb8…` |
| Wrappers Start/Stop, guards, icalls (não aplicáveis aqui) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, verificado contra main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-19.json` | `9f761dc8…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Unknowns (resumo)

- **U1** (bloqueante): entrada no landing pad de exceção, tipo filtrado (`w1==1` + `0x1b88dac`), semântica dos sumidouros null (`0x1b88980`, 9 sites) e bounds (`0x1b88988`, 5 checks).
- **U2**: alvos sem metadados — trio A0 (0x2fdf860 / 0x2fc1134 / 0x2fc1164), suspend helper 0x24de7f0, método de interface slot 8, alloc de array 0x1b887cc, helpers de exceção, classes dos 12 guards.
- **U3**: semântica do scheduler async void (timing, contexto, chamador, duração do join, destruição do host; sem Task para observar).
- **U4**: corpos dos callees gerenciados (`get_Instance`, `JoinLobbyByIdOptions..ctor`, método slot 8, trio A0, `Concat`, `Log`, `SetResult`/`SetException`).
- **U5**: regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela). O próprio censo marca `body_status UNKNOWN_not_recovered_by_inventory` e `can_accept_machine=false`.
- **U6**: internos dos helpers (`0x1b886e8`, `0x1b886fc`, `0x1b88694`, `0x1b8885c`, `0x1b88970`, `0x1b887cc`, `0x1b88980`, `0x1b88988`, `0x1b88dac`, `0x1b7ba44`, `0x24de7f0`, trio A0, helpers de exceção).
- **U7**: `Dispose`/`Current`/`Reset`/cancelamento — inaplicáveis ou não medidos nesta máquina async void.
- **U8**: factory/`.ctor`/`SetStateMachine` além dos stubs .cs; estado inicial -1 presumido, não medido; binding do parâmetro `lobby` não medido.
- **U9**: dependências T022/T023/T024/T025 (a certificação final depende delas; este trabalho delimitado NÃO espera a conclusão delas).
- **U10**: identidades estáticas (slots dos guards, conteúdos das 3 strings de log, nomes dos campos do Lobby em +0x10/+0x30 e do campo de options em +0x10, classe do array).
- **U11**: cobertura global — este contrato cobre exatamente uma máquina.

## Divergências

- Censo é subconjunto do desassembly (269/289): 20 instruções extras são a tabela de branches `0x20d1d90–0x20d1ddc`, só a primeira entrada alcançável no censo.
- Entrada no landing pad de exceção não provada (só a primeira entrada da tabela tem aresta no censo).
- O próprio censo recusa a certificação completa (`can_accept_machine=false`, `body_status UNKNOWN_not_recovered_by_inventory`); o desassembly completo da janela não anula esse flag (U5).

## Ressalvas para a revisão

- Este contrato é um **pending_candidate** (U1 bloqueante): a entrada no landing pad, o tipo filtrado e a semântica dos dois sumidouros não estão provados; o trio A0, o suspend helper e o método slot 8 são identificados por forma/slot apenas, sem metadados. A revisão independente decide done vs pending; **não** marcar done só com este contrato.
- A função de início sozinha **não** certifica o ciclo de vida async void: agendamento, retomada, observação da conclusão e destruição do host vivem fora deste recorte — e não há Task para o chamador observar.
- **Factory, .ctor e SetStateMachine NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, `Dispose`/`Current`/`Reset` nem existem nesta máquina async void.
- A certificação final depende de T024/T025 (U9).
