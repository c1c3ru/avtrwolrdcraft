# Notas — T026/STATE_MACHINE/02000b1f (filho 17/20 do sub-lote 5, lote 1)

Máquina: `<RandomLightsCoroutine>d__8`, typedef 2845, token `0x02000b1f`, dono `Game.Level.Arcade.Dancing.LevelArcadeDanceCarpet`. Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`, disposição `required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (636 bytes, SHA `5ba898ab738c0dd2ca6ef4124ad6bce18b20a8c01e8e85f320b1b735339144be`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo; o `objdump` do sistema não suporta aarch64). Resultado salvo em `move-next.asm.txt` (SHA `38de388fa5f9490288d849aa749b62e177b73a96bd80d27f3b7e256ad8f4c5c5`). Cruzamento com o censo: **159/159 endereços alcançáveis, 21/21 calls, 26/26 strict taken edges (+1 RET edge)** idênticos ao `flow-census/02000b1f.json` (SHA `0e002405d437b747d23f8c190b41f6a9af2c8a0e86814c1e8fe1536af8f5b29b`). Janela `0x1f239cc..0x1f23c48`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições** construída sobre esse desassembly: Estado 0 zera secretIndex e vai ao teste compartilhado. Estado 1 apaga a luz aleatória anterior; estado 2 apaga a luz do ritmo e avança secretIndex. O teste compartilhado acende a próxima luz (aleatória, ou do ritmo se _isSecretSong) e espera Random.Range(literal, 0.5)s. Infinito, com ciclo do ritmo.
3. **Cpp2IL** — `LevelArcadeDanceCarpet.cs` (2143 bytes, SHA `f94c4d85478411e7c4c017f86952196008d381f97acfe875ee04045956895607`, re-verificado): classe `<RandomLightsCoroutine>d__8` nas linhas 20–57 (5 campos), factory `RandomLightsCoroutine` na linha 77 com `[IteratorStateMachine]`, `get_Current` com `Length: 8` (linhas 31 e 37). `field_index`/`token`/`offset_address` dos campos NÃO foram recuperados (metadata ausente) — registrados como null em result.json.
4. **Spec** — `t026_proposed_tasks.json` (SHA `%s`): filho em `pending`, disposição `required_historical_169`, dependências T022/T023/T024/T025. A spec foi construída sobre a base `c353c918`/rev 1918, mas os SHAs do censo conferiram com a base desta rodada (main HEAD `9491571f`, rev 1919). Nenhum `tasks.json` da rev 1919 foi lido localmente nesta rodada; a revisão/cabeça vêm da instrução do coordenador.
5. **Limites do recorte** — Dispose/Reset/.ctor/factory/get_Current: só as declarações do `.cs` (get_Current `Length: 8`); nenhum corpo, token ou vaddr recuperado (U8). Nenhum SHA de corpo do piloto foi reutilizado para este filho. Unknowns explícitos em result.json: U1, U3, U5, U6, U7, U8, U9, U10, U11, U12, U13 (incluindo T024/T025 em U9).

## Divergências

Nenhuma: não existe contrato anterior deste filho para corrigir. As limitações do censo (conjunto alcançável parcial em jump-tables e landing pads, chamadas sem `metadata_targets`) estão registradas em `flow_census_crosscheck` e nos unknowns, não como divergências.

