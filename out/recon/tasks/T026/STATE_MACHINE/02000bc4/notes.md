# Notas — T026/STATE_MACHINE/02000bc4 (filho 20/20 do sub-lote 5, lote 1)

Máquina: `<PlayParticles>d__6`, typedef 3010, token `0x02000bc4`, dono `Game.Level.ContextualAnimation.LevelCAPodiumDropAreaHandler`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (312 bytes, SHA `b2d2a00c67d759f3b40439e5191e6db5a1d5e39e83ce8af8c685b06d19b2021c`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `e0588d9642027fa3537c84d41241a07dc5db530bc221cb122c2e56c579f40976`). Cruzamento com o censo: **78/78 endereços alcançáveis, 13/13 calls, 6/6 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000bc4.json` (SHA `4011fa9ee908f49b4f9f6c56e6e81824b013f570c07474cfd6548d1daf1c5e47`). Janela `0x1f59d38..0x1f59e70`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 habilita a emissão do ParticleSystem e rende um WaitUntil (predicado em delegate, método-alvo não recuperado). Estado 1 desabilita a emissão e termina.
3. **Cpp2IL** — `LevelCAPodiumDropAreaHandler.cs` (1981 bytes, SHA `735652ba994b2ff268303faebfab8aea1e2edac22bc9385e937ec7bcd73eff4c`, re-verificado): classe `<PlayParticles>d__6` nas linhas 6–42 (4 campos), factory `PlayParticles` na linha 68 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 16 e 22). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11, U12 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

