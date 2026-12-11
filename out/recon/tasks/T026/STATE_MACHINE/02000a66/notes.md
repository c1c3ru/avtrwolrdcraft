# Notas — T026/STATE_MACHINE/02000a66 (filho 1/20 do sub-lote 5, lote 1)

Máquina: `<Animate>d__2`, typedef 2660, token `0x02000a66`, dono `Game.Level.LevelArrowBoardArrow`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (164 bytes, SHA `f0054078f06416514cb82f52c2a83ac13b68f82769ff2dfd98c666432a47f1a5`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `83c01199431670254e36ae1e4bda78dfeda93fa014e4f9e2a2a5427fd4a768b6`). Cruzamento com o censo: **41/41 endereços alcançáveis, 5/5 calls, 3/3 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000a66.json` (SHA `169b698b18ec72d2696589aa4aabfc96aba60af1d79072067bedcbe42aa21fff`). Janela `0x1ef849c..0x1ef8540`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estados 0/1 compartilham um corpo: desloca mainTextureOffset.x em deltaTime*0.5 por frame, para sempre (Current=null, state=1, return true). Termina só via helper de null ou parada externa.
3. **Cpp2IL** — `LevelArrowBoardArrow.cs` (1376 bytes, SHA `49590e744d8adf5597beab9ce44d041d631b152592e0573d38f22db9703b0fbf`, re-verificado): classe `<Animate>d__2` nas linhas 7–42 (3 campos), factory `Animate` na linha 50 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 16 e 22). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

