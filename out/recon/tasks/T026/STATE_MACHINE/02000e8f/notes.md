# Notas — T026/STATE_MACHINE/02000e8f (filho 4/20 do sub-lote 7)

Máquina: `<Start>d__12`, typedef 3725, token `0x02000e8f`,
dono `Game.Home.HomeUserButtonsHolder`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (464 bytes,
   SHA `988590f8697448ca06c19f709935ecb8201eb03514110757313ffa47f4ab1ad6`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **116/116 endereços alcançáveis, 15/15 calls,
   21/21 taken edges idênticos** ao `flow-census/02000e8f.json` (SHA
   `f6f22235c18efc6075d0557dcef81ef9a86e85e3d250c9f8b8b23d7325b1c26e`).
   Janela `0x2058dfc..0x2058fcc`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Despacho: `cmp #2` + `b.hs 0x2058fb8` — estados 0 e 1 compartilham o
     mesmo caminho; estado >= 2 → `false`.
   - `state=-1` em `0x2058e58` **antes** de `IsDataReady` (`0x2058e5c`);
     não-pronto → yield null, estado 1.
   - Pronto: cadeia GOT (slot #0xa18, o mesmo de `02000e8b`) resolve o
     objeto de config; int em `+0x2c` com 4 saídas medidas:
     `0` → `Debug.LogError` (`0x2058ee4`) e `false`;
     `3` → `SetActive(_comingSoonButton, true)` e `false`;
     `2` → `DidRegisterToAvatarId()` (`0x2058f38`) e os dois `SetActive`
     mutuamente exclusivos (`_notSignedUserButton = !registered`,
     `_signedUserButton = registered`, via `mvn`+`and #1`), mais
     `SetActive(_muiltiplayerClickBlocker, byte GOT)`; outro valor
     diferente de zero → `false` sem efeito.
   - Nulos (config, `<>4__this`, botões, blocker) → helper `0x1b88980`
     (`0x2058fc8`).
3. **Cpp2IL** — `HomeUserButtonsHolder.cs` (2.124 bytes, SHA verificado no
   `fetch_log.json`): classe `d__12` nas linhas 6–41 (3 campos);
   `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` na linha 72; campos do dono nas linhas 44–56
   (`_signedUserButton` 0x20, `_notSignedUserButton` 0x28,
   `_comingSoonButton` 0x30, `_muiltiplayerClickBlocker` 0x40).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 116 instr., 464 B, arestas, 15 calls | `flow-census/02000e8f.json` + `.bin` | `f6f22235…` / `988590f8…` |
| Desassembly MoveNext (esta rodada) | `02000e8f/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/Game/Home/HomeUserButtonsHolder.cs` | ver `fetch_log.json` |
| Estado pending, deps T022–T025, 0 attempts | `tasks_rev1919.json` (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 7 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`; mais os 4 `input_refs` da fila, também
ausentes localmente e não usados.

## O que NÃO foi reaproveitado

Não existe contrato anterior para este filho. Primeiro contrato temporal da
máquina, construído nesta rodada. A exclusão mútua dos dois botões de usuário
(`mvn` + `and #1`) foi medida instrução por instrução, não inferida do nome
dos campos.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (duas cadeias).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (config, mensagem de log, byte do blocker).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `IsDataReady`.
- **U11** — identidade do objeto de config e significado do int `+0x2c`.
- **U12** — semântica de `DidRegisterToAvatarId`.
- **U13** — identidade do byte GOT do blocker multiplayer.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O `switch` de 4 saídas foi medido por comparação (`cmp #3`, `cmp #2`,
  `cbnz`); os significados 0/2/3 são descrições do comportamento observado,
  não nomes de enum — o enum real não foi recuperado (U11).
