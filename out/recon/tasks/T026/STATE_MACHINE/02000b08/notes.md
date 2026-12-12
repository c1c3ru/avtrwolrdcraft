# Notas — T026/STATE_MACHINE/02000b08 (filho 13/20 do sub-lote 5, lote 1)

Máquina: `<SpawnTickets>d__51`, typedef 2822, token `0x02000b08`, dono `Game.Level.ArcadeBasketball.LevelArcadeBasketballDropArea`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (408 bytes, SHA `f64cf7b7c8cca04c855f3d21511c106ed312d8411921b351d97e17456ad93f78`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `318cc5e1ca2e407940ede6a64f5246b24c8abce89e3be3d81c5991db4308d101`). Cruzamento com o censo: **102/102 endereços alcançáveis, 12/12 calls, 13/13 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000b08.json` (SHA `a6666cbc2336226f14fecbaed9338ca81af1b62b651ae906f708e8c01ce90300`). Janela `0x1f1e5f4..0x1f1e78c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Loop finito, gêmeo de 02000aff: imprime um ticket por retomada com WaitForSeconds(0xb30018) entre eles. A contagem aqui é score / _pointsPerTicket (divisão inteira sdiv). Se TryInstantiate falhar, termina com false.
3. **Cpp2IL** — `LevelArcadeBasketballDropArea.cs` (4697 bytes, SHA `064bafc37b4ab7a144d7e2270ce5804eb1cbc95c520208d114fb32fc160d3390`, re-verificado): classe `<SpawnTickets>d__51` nas linhas 6–43 (5 campos), factory `SpawnTickets` na linha 141 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 17 e 23). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U10, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

