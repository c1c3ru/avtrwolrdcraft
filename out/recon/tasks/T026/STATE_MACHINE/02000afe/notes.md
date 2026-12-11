# Notas — T026/STATE_MACHINE/02000afe (filho 11/20 do sub-lote 5, lote 1)

Máquina: `<CountdownToRace>d__62`, typedef 2812, token `0x02000afe`, dono `Game.Level.RacingGame.LevelRacingGameManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1344 bytes, SHA `0bd0dfec3ba23276991efb0fc9f271968cec14ded8f0cb5ba32ffc93f12a2bf2`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `e5e6ef9ea4ab7f6d88264d364abeb9c66f60db0956e6223ff7f1d5042b7ad709`). Cruzamento com o censo: **336/336 endereços alcançáveis, 57/57 calls, 48/48 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000afe.json` (SHA `3cadc0af3f58d6dc856fc298f596e0a72a56d4c2556e451d4f78aba0f65a5b81`). Janela `0x1f1c520..0x1f1ca60`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Contagem regressiva 3-2-1-GO: estado 0 prepara a corrida (sons, textos, posições) e mostra "3"; estado 1 decrementa o contador, atualiza o texto com tween de escala e espera 1.0s; ao chegar a 0, mostra o texto final, espera 1.0s -> estado 2, que habilita os botões, invoca onCountdownEnd, toca o som e chama RestartGame, terminando.
3. **Cpp2IL** — `LevelRacingGameManager.cs` (8260 bytes, SHA `0f842c1fb04f6c4f9fe9f1967f9f29f6beb75f6aa8f2c92fa7cbd141684f9e9c`, re-verificado): classe `<CountdownToRace>d__62` nas linhas 6–43 (5 campos), factory `CountdownToRace` na linha 201 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 17 e 23). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U2, U3, U4, U5, U6, U7, U8, U9, U11, U12 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

