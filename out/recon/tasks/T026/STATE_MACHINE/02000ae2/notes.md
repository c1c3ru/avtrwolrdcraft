# Notas — T026/STATE_MACHINE/02000ae2 (filho 8/20 do sub-lote 5, lote 1)

Máquina: `<Timer>d__25`, typedef 2784, token `0x02000ae2`, dono `Game.Level.Supermarket.FoodDelivery.FoodDeliveryManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (248 bytes, SHA `42a5709c010119f77e680caa9cf1bd6b0b25e28f4e854230c87046fa6cf5a6de`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `67e428973ec7362c5be79e2d6c0c56b6cbb0f26b5aaa2896b4f056e7c8058b49`). Cruzamento com o censo: **62/62 endereços alcançáveis, 9/9 calls, 9/9 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000ae2.json` (SHA `467b72a55ce3ae2f5cb3b7adc295d323bf44177b1ab50895b267faba71cb8dcf`). Janela `0x1f13034..0x1f1312c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 cria um único WaitForSeconds(1.0) reutilizado e notifica o tempo; estado 1 decrementa _timeLeft por segundo, notifica, e ao chegar a 0 chama OnTimeUp e termina. Para se o jogo não estiver rodando.
3. **Cpp2IL** — `FoodDeliveryManager.cs` (3329 bytes, SHA `c68cf244b2ab0f68c9ba9bf1c1adcf81ec451d22e28a1bfd319b3ffec28bc2a7`, re-verificado): classe `<Timer>d__25` nas linhas 27–63 (4 campos), factory `Timer` na linha 115 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 37 e 43). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

