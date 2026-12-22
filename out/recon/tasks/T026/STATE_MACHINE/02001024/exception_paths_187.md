# T026/STATE_MACHINE/02001024: regiões de exceção (#187)

- Máquina async `<InitInternal>d__16` de `PWC.Multiplayer.MPClient`; `MoveNext` em 0x20c4aac.
- FDE 0x20c4aac–0x20c4d34 (igual à janela do método).
- 20 entradas na tabela de chamadas, 15 protegidas, 12 tratadores; tipos capturados: `...`, `22Il2CppExceptionWrapper`.
- 10 de 10 landing pads que capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam a `SetException` em algum caminho. Os outros: 0x20c4d20 (cleanup); 0x20c4d30 (catch:...) (a limpeza e o `catch (...)` que protegem o próprio tratador).

## Trecho protegido → tratador

| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |
|---|---|---|---|---:|
| 0x20c4b10–0x20c4b1c | 0x20c4c8c | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4b20–0x20c4b28 | 0x20c4c7c | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4b2c–0x20c4b38 | 0x20c4c78 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4b4c–0x20c4b54 | 0x20c4c6c | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4b60–0x20c4b80 | 0x20c4c74 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4b98–0x20c4ba4 | 0x20c4c84 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4ba4–0x20c4bac | 0x20c4c90 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4bec–0x20c4c18 | 0x20c4c88 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4c5c–0x20c4c60 | 0x20c4c90 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4c60–0x20c4c64 | 0x20c4c80 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4c64–0x20c4c68 | 0x20c4c8c | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4c68–0x20c4c6c | 0x20c4c70 | 0x20c4c90 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4ca8–0x20c4cc0 | 0x20c4d20 | 0x20c4d20 | cleanup | 0 |
| 0x20c4d10–0x20c4d20 | 0x20c4d20 | 0x20c4d20 | cleanup | 0 |
| 0x20c4d24–0x20c4d28 | 0x20c4d30 | 0x20c4d30 | catch `...` | 2 |

## Onde termina a exceção recebida por cada landing pad

Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; `propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas dentro do próprio tratador.

| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |
|---|---|---|---|---:|
| 0x20c4c6c | 0x20c4c90 | fault 8, propagate 16 | sim | 1 |
| 0x20c4c70 | 0x20c4c90 | fault 112, propagate 224 | sim | 1 |
| 0x20c4c74 | 0x20c4c90 | fault 16, propagate 32 | sim | 2 |
| 0x20c4c78 | 0x20c4c90 | fault 8, propagate 16 | sim | 1 |
| 0x20c4c7c | 0x20c4c90 | fault 8, propagate 16 | sim | 1 |
| 0x20c4c80 | 0x20c4c90 | fault 20, propagate 40 | sim | 1 |
| 0x20c4c84 | 0x20c4c90 | fault 12, propagate 24 | sim | 1 |
| 0x20c4c88 | 0x20c4c90 | fault 84, propagate 168 | sim | 2 |
| 0x20c4c8c | 0x20c4c90 | fault 20, propagate 40 | sim | 2 |
| 0x20c4c90 | 0x20c4c90 | fault 12, propagate 24 | sim | 1 |
| 0x20c4d20 | 0x20c4d20 | propagate 112 | não | 1 |
| 0x20c4d30 | 0x20c4d30 | propagate 56 | não | 1 |

## MoveNext por estado de partida

| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |
|---|---|---|---|---|---:|
| -2 | suspend | não | ret | 0 | 4 |
| -2 | fault | sim | ret | -2 | 112 |
| -2 | propagate | sim | noreturn_call | 0 | 24 |
| -2 | complete | não | ret | -2 | 56 |
| -2 | fault | não | ret | -2 | 40 |
| -2 | throw | não | noreturn_call | inalterado | 40 |
| -2 | propagate | sim | noreturn_call | inalterado | 260 |
| -2 | cut | não | loop_bound | inalterado | 2 |
| -1 | suspend | não | ret | 0 | 4 |
| -1 | fault | sim | ret | -2 | 112 |
| -1 | propagate | sim | noreturn_call | 0 | 24 |
| -1 | complete | não | ret | -2 | 56 |
| -1 | fault | não | ret | -2 | 40 |
| -1 | throw | não | noreturn_call | inalterado | 40 |
| -1 | propagate | sim | noreturn_call | inalterado | 260 |
| -1 | cut | não | loop_bound | inalterado | 2 |
| 0 | complete | não | ret | -2 | 56 |
| 0 | fault | não | ret | -2 | 32 |
| 0 | throw | não | noreturn_call | -1 | 32 |
| 0 | propagate | sim | noreturn_call | -1 | 200 |
| 0 | fault | sim | ret | -2 | 76 |
| 0 | cut | não | loop_bound | -1 | 2 |
| 1 (outro) | suspend | não | ret | 0 | 4 |
| 1 (outro) | fault | sim | ret | -2 | 112 |
| 1 (outro) | propagate | sim | noreturn_call | 0 | 24 |
| 1 (outro) | complete | não | ret | -2 | 56 |
| 1 (outro) | fault | não | ret | -2 | 40 |
| 1 (outro) | throw | não | noreturn_call | inalterado | 40 |
| 1 (outro) | propagate | sim | noreturn_call | inalterado | 260 |
| 1 (outro) | cut | não | loop_bound | inalterado | 2 |

## Conferência

- Lote 04: `MoveNext` no mesmo endereço (sim); o desconhecido bloqueante era U5 (exception_regions), que a tabela acima responde para o mapa trecho→tratador.
- Censo: alcança 154 instruções; a caminhada executou 162 (154 do censo, 8 fora dele, nos tratadores).

## Desconhecidos

- E1: se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a aresta de exceção, sem olhar o método chamado
- E2: resultado da checagem de tipo em tempo de execução no tratador (os dois lados são seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada
- E3: a aresta de exceção é tomada uma vez por tratador em cada caminho

**evidence_for_review**: mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
