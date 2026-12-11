# Notas — T026/STATE_MACHINE/02000aad (filho 5/20 do sub-lote 5, lote 1)

Máquina: `<AnimateExplosion>d__9`, typedef 2731, token `0x02000aad`, dono `Game.Level.WaterSlide.LevelSlidePhotobooth`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (900 bytes, SHA `1696ab5058280fc60bbdaef226b49392145b6d64520f4d4fc4cb0ae7f914fef4`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `3e6c1b81b232d5d9c8a1e63a21fb0a0a25b44daa7cf422a0d7550b80df9000c2`). Cruzamento com o censo: **225/225 endereços alcançáveis, 36/36 calls, 18/18 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000aad.json` (SHA `de0776b54d09bddcfa39eb9f4044fdf013433b0f7f10e6475b53be0deda3a394`). Janela `0x1f03ddc..0x1f04160`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 toca um som, escala um flash e inicializa o contador (16 iterações); o corpo compartilhado cria um objeto por iteração com tweens LeanTween (scale/value, easeOutQuint, onUpdate/onComplete) e espera WaitForSeconds(literal 0xb30054, valor não lido). Estado 1 incrementa o contador e termina após 16 iterações.
3. **Cpp2IL** — `LevelSlidePhotobooth.cs` (2418 bytes, SHA `d46ef1928c9c7ae4726131125e56c50807327ab3636ce393d0acf63f98d73aa2`, re-verificado): classe `<AnimateExplosion>d__9` nas linhas 30–66 (4 campos), factory `AnimateExplosion` na linha 80 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 40 e 46). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

