# Notas — T026/STATE_MACHINE/02000a9c (filho 2/20 do sub-lote 5, lote 1)

Máquina: `<ChangeToNextAnimationAfterIdle>d__11`, typedef 2714, token `0x02000a9c`, dono `Game.Level.LevelPeriodicSpine`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (336 bytes, SHA `f99bc283a9c7629026283fc819cc09b80569afe90217db90359598301f64f9e3`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `e702c0551fd1364ebce8f34ae67a9a0ea8b80013cae318c0de0d3ecaf99ffc09`). Cruzamento com o censo: **84/84 endereços alcançáveis, 10/10 calls, 11/11 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000a9c.json` (SHA `487e944d246d9cf8f489c6a2f0c59311429c8de5d847a888415fa6626bb35c7e`). Janela `0x1efffb4..0x1f00104`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estados 0/1 compartilham um corpo: sorteia um período, escolhe a próxima animação periódica (evitando repetir a atual), toca-a via Spine e espera WaitForSeconds(período). Infinito.
3. **Cpp2IL** — `LevelPeriodicSpine.cs` (2157 bytes, SHA `9862a206f66dc762dbf91302f82dcd6942b1a5a42b68f895bfa28bd98fd54ded`, re-verificado): classe `<ChangeToNextAnimationAfterIdle>d__11` nas linhas 6–41 (3 campos), factory `ChangeToNextAnimationAfterIdle` na linha 65 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 15 e 21). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

