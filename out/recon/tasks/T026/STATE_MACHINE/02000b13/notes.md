# Notas — T026/STATE_MACHINE/02000b13 (filho 14/20 do sub-lote 5, lote 1)

Máquina: `<TurnOffDispenser>d__7`, typedef 2833, token `0x02000b13`, dono `Game.Level.Arcade.LevelSlushyDispenser`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (240 bytes, SHA `db579b63ae885859f9ce16cfb50f4b63b30237ad02e02ac334d18db1b9daa10f`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `716ce06235e2dbd9ae9a6a741f4d8a99305ffcfccac3ae03142409d8041bd765`). Cruzamento com o censo: **60/60 endereços alcançáveis, 7/7 calls, 5/5 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000b13.json` (SHA `212c0e8afbf92f46a3f43af348e171860b0c3b99246a3e2262d84043e4becbf4`). Janela `0x1f20590..0x1f20680`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 espera WaitForSeconds(seconds). Estado 1 inverte dois booleans do dono (_direction +0x90, campo da classe base sem nome recuperado; _isActive +0xa4) e faz duas chamadas virtuais por vtable (alvos desconhecidos), terminando.
3. **Cpp2IL** — `LevelSlushyDispenser.cs` (2154 bytes, SHA `531b5ca61662b639257741ffdb41b194f811788e87f6c9359debf9da12827baa`, re-verificado): classe `<TurnOffDispenser>d__7` nas linhas 6–42 (4 campos), factory `TurnOffDispenser` na linha 75 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 16 e 22). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U4, U5, U6, U7, U8, U9, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

