# Notas — T026/STATE_MACHINE/02000aff (filho 12/20 do sub-lote 5, lote 1)

Máquina: `<PrintTickets>d__71`, typedef 2813, token `0x02000aff`, dono `Game.Level.RacingGame.LevelRacingGameManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (432 bytes, SHA `b7f1274f28a3b53b277c555a88eaaaa85c9f60d9d5056712e5df7b475d684e26`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `592ecdcac5ecc02312d4bbba361aad1c95c7370ba96b0e44a170ec833f7985e8`). Cruzamento com o censo: **108/108 endereços alcançáveis, 12/12 calls, 13/13 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000aff.json` (SHA `fa621b3aaf74f3333b9b937833f9a75da511c38baf4c19bc7df093d1ae5b9c57`). Janela `0x1f1caac..0x1f1cc5c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Loop finito: imprime um ticket por retomada — instancia via TryInstantiate, toca som, chama PerformBasicDrop — com WaitForSeconds(0xb30018) entre eles. A contagem é trunc(timer/10), com guardas para +Inf (vira INT_MIN -> 0 iterações) e NaN (fcvtzs -> 0 -> 0 iterações). Se TryInstantiate falhar, termina com false.
3. **Cpp2IL** — `LevelRacingGameManager.cs` (8260 bytes, SHA `0f842c1fb04f6c4f9fe9f1967f9f29f6beb75f6aa8f2c92fa7cbd141684f9e9c`, re-verificado): classe `<PrintTickets>d__71` nas linhas 46–83 (5 campos), factory `PrintTickets` na linha 231 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 57 e 63). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U10, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

