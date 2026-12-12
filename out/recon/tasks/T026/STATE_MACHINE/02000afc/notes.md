# Notas — T026/STATE_MACHINE/02000afc (filho 10/20 do sub-lote 5, lote 1)

Máquina: `<InstructionsAnimation>d__7`, typedef 2810, token `0x02000afc`, dono `Game.Level.RacingGame.LevelRacingGameInfoCover`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (208 bytes, SHA `3c8279213fe5df4dd75ccdd7c9d22e91222abb473362cd9782c790d70c53fb16`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `1b3352b51a5a45d02b9e4cb2f5b34259acce44bdd42e999ae938b2d4ae7c22c8`). Cruzamento com o censo: **52/52 endereços alcançáveis, 7/7 calls, 7/7 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000afc.json` (SHA `adddf23b0b8ad5d1969edf2dc89e1e517e58f1432099e6a9ab7205644a677f98`). Janela `0x1f19214..0x1f192e4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 rende direto WaitForSeconds(1.0). Estado 1 inverte o activeSelf do _panel e rende 1.0s. Pisca o painel a cada segundo, para sempre.
3. **Cpp2IL** — `LevelRacingGameInfoCover.cs` (1643 bytes, SHA `d4d56195f54e609dfbfdc02de1141b02f3cd97b83853853495892f6441cc5ac4`, re-verificado): classe `<InstructionsAnimation>d__7` nas linhas 6–41 (3 campos), factory `InstructionsAnimation` na linha 52 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 15 e 21). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

