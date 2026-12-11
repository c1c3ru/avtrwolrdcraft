# Notas — T026/STATE_MACHINE/02000ab4 (filho 6/20 do sub-lote 5, lote 1)

Máquina: `<Movement>d__35`, typedef 2738, token `0x02000ab4`, dono `Game.Level.MovingTraingBackground.MovingBG`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (244 bytes, SHA `0f76c17b149763264823f09b90e90df7c28e9221c2c48edeb67399415f3a7495`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `58fc18f6bc1c0b9e1e034b02f10974eda9b1b84510049ec591a545084a11e1ee`). Cruzamento com o censo: **61/61 endereços alcançáveis, 7/7 calls, 9/9 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000ab4.json` (SHA `2761dd9cfe6978dfd1d38253f5f9584aad9e8668f0e56988920d45ddbd832d7a`). Janela `0x1f06fe0..0x1f070d4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 captura o material do sprite e o offset.x inicial; o corpo compartilhado desloca mainTextureOffset.x por deltaTime*moveSpeed*mainSpeed (negado se _isBackwards) a cada retomada, para sempre (Current=null, state=1).
3. **Cpp2IL** — `MovingBG.cs` (4869 bytes, SHA `a2ba0f50d2898ad9672796e8a7c2f93e9c9a20092f7454210b4e6dc5da6ef8df`, re-verificado): classe `<Movement>d__35` nas linhas 6–43 (5 campos), factory `Movement` na linha 157 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 17 e 23). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

