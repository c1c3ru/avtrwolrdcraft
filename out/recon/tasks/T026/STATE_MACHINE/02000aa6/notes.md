# Notas — T026/STATE_MACHINE/02000aa6 (filho 3/20 do sub-lote 5, lote 1)

Máquina: `<SlideItems>d__7`, typedef 2724, token `0x02000aa6`, dono `Game.Level.WaterSlide.LevelSlideExit`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (960 bytes, SHA `f9697cf77b718b894031f6e6663efaa8252ce162b30e88810bb89b288ea769b5`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `90dda4e8d3ea71ec0b8829cb4eca900b85d6d4d3afbaafd6359306e311ecb06d`). Cruzamento com o censo: **233/233 endereços alcançáveis, 43/43 calls, 29/29 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000aa6.json` (SHA `99bde38186023180ab35ec0af3400bf2bbf50734af5ee508456c853dddd18c19`). Janela `0x1f02478..0x1f02838`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
   Endereços só no desassembly (fora do conjunto alcançável do censo): 7 — 0x1f027ac, 0x1f027b0, 0x1f027b4, 0x1f027b8, 0x1f027bc, 0x1f027c0, 0x1f02808.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 obtém a lista de prefabs via TrySpawnObjectsFromBulkData e a enumera, reposicionando cada item; se a lista vier vazia, rende null e vai ao estado 1. Estado 1 continua a enumeração; ao esgotar, o estado 2 processa os itens um a um com WaitForSeconds(2.0) entre eles. Há blocos de landing-pad de exceção fora do conjunto alcançável do censo (7 endereços).
3. **Cpp2IL** — `LevelSlideExit.cs` (1765 bytes, SHA `48b8f29d9c82439f1b8abe9e919aa460f97705729ee78ccd17eb21e675fc963b`, re-verificado): classe `<SlideItems>d__7` nas linhas 6–43 (5 campos), factory `SlideItems` na linha 65 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 17 e 23). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U2, U3, U5, U6, U7, U8, U9, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

