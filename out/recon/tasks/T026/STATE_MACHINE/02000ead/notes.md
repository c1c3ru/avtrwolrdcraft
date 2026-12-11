# Notas — T026/STATE_MACHINE/02000ead (sub-lote 10 do lote 2, T026)

Máquina: `<ScrollToStart>d__18`, typedef 3755, token `0x02000ead`,
dono `PWC.ChangeWorldMenuButton`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (280 bytes, SHA `8a5e9ed9de22123ac8e964327320116dcbb115928bfeaee49ca3c1d4e8e633ec`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). A regeneração é idêntica ao `move-next.asm.txt` (70/70 linhas, SHA `37c87b03a2c26ca5738ad0fa4e0f0d2c0907a08029c7503f40a0a832c8b2effe`); nenhum re-escrita foi necessária. Cruzamento com o censo: **70/70 endereços alcançáveis, 9/9 calls, 14/14 taken edges** idênticos ao `census.json` (SHA `5d4a1b559c8760ee6c5c0a922d4e36b0242cd6145e3e7180f82972a6db3a4c0c`), mais a aresta RET em `0x2064ce0` (o censo registra 15 arestas non-fallthrough: 14 taken + 1 RET). Janela `0x2064bd0..0x2064ce8`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`, `unknown_control=[]` (sem jump table, sem `br` indireto na janela).

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x2064bfc`, `cmp #1` → estado 1 (`0x2064c30`), `cbnz -> 0x2064cd4` (qualquer outro estado → `false`).
   - Estado 0 (`0x2064bfc`): guarda de init de classe primeiro (`0x2064bd0`–`0x2064bf8`); `Current (+0x18) = null` em `0x2064c0c`, `state = -1` em `0x2064c1c` **antes** da barreira de escrita (`0x2064c20`); `state = 1` em `0x2064c28`, `return true`. Único yield da máquina; valor observável `null` (U2).
   - Estado 1 (`0x2064c30`): `state = -1` em `0x2064c38` **antes** de qualquer trabalho; `<>4__this (+0x20)` carregado em `0x2064c30`, nulo → sumidouro de throw (`0x2064c3c` → `0x2064ce4`); `_scrollRect (+0x48)` carregado em `0x2064c48` (offset confirmado em owner.cs:52); `op_Inequality (_scrollRect, null)` em `0x2064c68` — Unity-nulo → `return false` (T3).
   - Ponteiro em `_scrollRect +0x20` carregado em `0x2064c7c` (nome do campo **não** está no owner.cs — tipo UnityEngine, U6); `op_Inequality` em `0x2064c98` — Unity-nulo → `return false` (T4).
   - Trabalho (T5): `get_anchoredPosition` em `0x2064cb4`, `fmov s0, wzr` em `0x2064cc8`, `set_anchoredPosition` em `0x2064cd0` — na leitura HFA padrão, `anchoredPosition.x = 0`, `y` preservado (U6) — e `return false`. Sem segundo yield.
   - Pós-término / outro estado (T6): `cbnz` em `0x2064c08` → `false`; idempotente.
   - Sumidouro de nulo (T7): 6 `cbz` (`0x2064c3c`, `0x2064c74`, `0x2064ca4`, `0x2064cac`, `0x2064cbc`, `0x2064cc4`) convergem para `BL 0x1b88980` em `0x2064ce4` (última instrução da janela); efeito desconhecido (U5).
   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs: owner.cs:12, owner.cs:18, owner.cs:25, owner.cs:30, owner.cs:33, owner.cs:36, owner.cs:39). Em particular, Dispose **não** pode ser afirmado como noop aqui.

3. **Cpp2IL** — `owner.cs` (2424 bytes, SHA `a9f9072265657a66070efb885c2df9111976a84130174f83959d3f12742a2a78`, re-verificado): classe `d__18` em owner.cs:6 (3 campos: owner.cs:8, owner.cs:9, owner.cs:10), `MoveNext` em owner.cs:27, factory `ScrollToStart` em owner.cs:79 com `[IteratorStateMachine]` na linha anterior, `_scrollRect` em owner.cs:52.

4. **Fila (cópia local rev 2087)** — registro do filho lido em `batch-02/tasks-main.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`, igual à base do lote): estado `pending`, dependências `T022/T023/T024/T025`, attempts `[]`, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — nenhum wrapper medido nesta rodada (`scheduler_boundary` com status `NOT_MEASURED_IN_THIS_RUN`); a função de início sozinha **não** certifica a coroutine (U10).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 70 instr., 280 B, arestas, 9 calls | `census.json` + `census.bin` | `5d4a1b55…` / `8a5e9ed9…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `37c87b03…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `a9f90722…` |
| Registro de download/verificação | `_evidence.json` | `42178a6d… |
| Spec do filho (lote 2, batch 10) | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Fila rev 2087, filho pending | `batch-02/tasks-main.json` | `dd1564be…` |

## Divergências

- `_evidence.json` registra `asm_bytes` 2368 para `move-next.asm.txt`, mas o arquivo em disco tem 2372 bytes. O SHA confere (`37c87b03…`) e a regeneração com capstone nesta rodada é idêntica ao arquivo (70/70 linhas); o conteúdo está verificado e só a contagem de bytes no `_evidence.json` é tratada como erro de registro. Nenhuma re-escrita da evidência foi necessária.
- Nenhuma outra divergência: censo, bin, owner.cs e fila conferem com a spec e com a base do lote.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T022/T023/T024/T025 (U9).
- O registro da fila lido localmente é da cópia rev 2087 (`batch-02/tasks-main.json`, SHA `dd1564be…`), igual à base do lote — o estado `pending` foi verificado contra ela nesta rodada.
