# Notas — T026/STATE_MACHINE/02000ae8 (filho 9/20 do sub-lote 5, lote 1)

Máquina: `<UpdateTimer>d__12`, typedef 2790, token `0x02000ae8`, dono `Game.Level.TimedLocker.LevelTimedLocker`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (348 bytes, SHA `26652d90538f9fda30a94c4219e9031dd75c37aaff9915bbfd86a00036902038`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `0e8a6f529c3003ba9e6983c6a411414ad1c01fe37cab125898df4084dd42a131`). Cruzamento com o censo: **87/87 endereços alcançáveis, 16/16 calls, 9/9 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000ae8.json` (SHA `698adefedb099375ad79d1ccad04d371794e004f5eb0649ad7e00ad62f2360e3`). Janela `0x1f13df0..0x1f13f4c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estados 0/1 compartilham um corpo: mede o tempo decorrido desde _startingTime com DateTime.Now; se passar de _interval, desliga _isTimerRunning; exibe o tempo e espera WaitForSeconds(1.0). O tick continua mesmo após o intervalo expirar.
3. **Cpp2IL** — `LevelTimedLocker.cs` (2174 bytes, SHA `a149ecce06c114e520fa11557e01e3c15554c884ae6b133b49c48486c452af9c`, re-verificado): classe `<UpdateTimer>d__12` nas linhas 6–41 (3 campos), factory `UpdateTimer` na linha 76 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 15 e 21). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U2, U3, U5, U6, U7, U8, U9, U11 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

