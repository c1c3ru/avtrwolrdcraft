# Notas — T026/STATE_MACHINE/02000ab7 (filho 7/20 do sub-lote 5, lote 1)

Máquina: `<BlinkLight>d__20`, typedef 2741, token `0x02000ab7`, dono `Game.Level.MovingTraingBackground.LevelStationButton`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (548 bytes, SHA `3133ffda37e3c76ee712b545d061f1c20223cf25595b5d56b6af71db756a7722`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `b4228b9b93742e05abbfda6a41fb1d912218806c9b1640115b32d07a42e61f18`). Cruzamento com o censo: **137/137 endereços alcançáveis, 19/19 calls, 18/18 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000ab7.json` (SHA `bbc39b78ef67a651912784f7a7f4651d2eeffbae45494e08bddb321c5aa46a62`). Janela `0x1f08310..0x1f08534`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 carrega o estado do botão e rende WaitForSeconds(0.5) -> estado 1. Estado 1 pinta o sprite de branco e apaga a luz, rende 0.5s -> estado 2. Estado 2 pinta com a cor do estado e acende a luz, rende 0.5s -> estado 1. Pisca 1<->2 para sempre.
3. **Cpp2IL** — `LevelStationButton.cs` (2823 bytes, SHA `79127b26035cb627f4bea4154b30cf2afaae1cab0cf118cd6dc1ac8763f25324`, re-verificado): classe `<BlinkLight>d__20` nas linhas 6–42 (4 campos), factory `BlinkLight` na linha 77 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 16 e 22). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U2, U3, U5, U6, U7, U8, U9, U11, U12 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

