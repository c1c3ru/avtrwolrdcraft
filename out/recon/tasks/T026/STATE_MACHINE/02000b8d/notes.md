# Notas — T026/STATE_MACHINE/02000b8d (filho 19/20 do sub-lote 5, lote 1)

Máquina: `<WaitForSpineBgAnimation>d__5`, typedef 2955, token `0x02000b8d`, dono `Game.Level.ContextualAnimation.LevelCABinocularsDropAreaHandler`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (180 bytes, SHA `f54a26f86c1dcfc1a1abd3e8427d7c6a66f2d9a0b9ac99b75fd90f14af7ec0c8`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `44d4adc8219434b4b2179e8f5aab008a02e3bd71205d13fae6a39b1e2dfa1773`). Cruzamento com o censo: **45/45 endereços alcançáveis, 6/6 calls, 6/6 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000b8d.json` (SHA `2ecf6f50ccd1c814b43c59d288129f34a80532d93b6c1b3583edcd7d1e1a8584`). Janela `0x1f4755c..0x1f47610`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Dois passos: estado 0 espera WaitForSeconds(3.0); estado 1 dispara TriggerSpineBgAnimation no _bgTriggeredByBinoculars e termina.
3. **Cpp2IL** — `LevelCABinocularsDropAreaHandler.cs` (2010 bytes, SHA `696606239fe1fe2c8c714e3cf1e59d3da2a22727472ab5f7867460498a9dc546`, re-verificado): classe `<WaitForSpineBgAnimation>d__5` nas linhas 6–41 (3 campos), factory `WaitForSpineBgAnimation` na linha 64 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 15 e 21). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

