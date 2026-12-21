# T026/STATE_MACHINE/02001033: regiões de exceção (#187)

- Máquina async `<InitInternal>d__32` de `PWC.Multiplayer.MPHost`; `MoveNext` em 0x20c9cf0.
- FDE 0x20c9cf0–0x20ca1a4 (igual à janela do método).
- 40 entradas na tabela de chamadas, 35 protegidas, 26 tratadores; tipos capturados: `...`, `22Il2CppExceptionWrapper`.
- 24 de 24 landing pads que capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam a `SetException` em algum caminho. Os outros: 0x20ca190 (cleanup); 0x20ca1a0 (catch:...) (a limpeza e o `catch (...)` que protegem o próprio tratador).

## Trecho protegido → tratador

| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |
|---|---|---|---|---:|
| 0x20c9de4–0x20c9df0 | 0x20ca0e8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9df4–0x20c9dfc | 0x20ca0cc | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e00–0x20c9e0c | 0x20ca0c8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e10–0x20c9e1c | 0x20ca0f8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e1c–0x20c9e24 | 0x20ca0fc | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e64–0x20c9e70 | 0x20ca0ec | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e84–0x20c9e8c | 0x20ca0a8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9e98–0x20c9eb8 | 0x20ca0b4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9ed0–0x20c9ed8 | 0x20ca0ec | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9ee0–0x20c9eec | 0x20ca0e0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9ef0–0x20c9ef8 | 0x20ca0bc | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9efc–0x20c9f08 | 0x20ca0b8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f0c–0x20c9f18 | 0x20ca0f8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f1c–0x20c9f28 | 0x20ca0f4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f28–0x20c9f34 | 0x20ca0f0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f44–0x20c9f48 | 0x20ca0dc | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f58–0x20c9f60 | 0x20ca0d8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f74–0x20c9f7c | 0x20ca0e4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9f88–0x20c9f90 | 0x20ca100 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9fb0–0x20c9fb4 | 0x20ca0d4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9ff0–0x20c9ff8 | 0x20ca0b0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca004–0x20ca024 | 0x20ca0c4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca03c–0x20ca044 | 0x20ca0a4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca050–0x20ca070 | 0x20ca0ac | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca084–0x20ca088 | 0x20ca100 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca088–0x20ca08c | 0x20ca0fc | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca08c–0x20ca090 | 0x20ca0f4 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca090–0x20ca094 | 0x20ca0f0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca094–0x20ca098 | 0x20ca0d0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca098–0x20ca09c | 0x20ca0e8 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca09c–0x20ca0a0 | 0x20ca0c0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca0a0–0x20ca0a4 | 0x20ca0e0 | 0x20ca100 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20ca118–0x20ca130 | 0x20ca190 | 0x20ca190 | cleanup | 0 |
| 0x20ca180–0x20ca190 | 0x20ca190 | 0x20ca190 | cleanup | 0 |
| 0x20ca194–0x20ca198 | 0x20ca1a0 | 0x20ca1a0 | catch `...` | 2 |

## Onde termina a exceção recebida por cada landing pad

Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; `propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas dentro do próprio tratador.

| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |
|---|---|---|---|---:|
| 0x20ca0a4 | 0x20ca100 | fault 84, propagate 168 | sim | 1 |
| 0x20ca0a8 | 0x20ca100 | fault 8, propagate 16 | sim | 1 |
| 0x20ca0ac | 0x20ca100 | fault 168, propagate 336 | sim | 2 |
| 0x20ca0b0 | 0x20ca100 | fault 88, propagate 176 | sim | 1 |
| 0x20ca0b4 | 0x20ca100 | fault 16, propagate 32 | sim | 2 |
| 0x20ca0b8 | 0x20ca100 | fault 84, propagate 168 | sim | 1 |
| 0x20ca0bc | 0x20ca100 | fault 84, propagate 168 | sim | 1 |
| 0x20ca0c0 | 0x20ca100 | fault 380, propagate 760 | sim | 1 |
| 0x20ca0c4 | 0x20ca100 | fault 176, propagate 352 | sim | 2 |
| 0x20ca0c8 | 0x20ca100 | fault 8, propagate 16 | sim | 1 |
| 0x20ca0cc | 0x20ca100 | fault 8, propagate 16 | sim | 1 |
| 0x20ca0d0 | 0x20ca100 | fault 288, propagate 576 | sim | 1 |
| 0x20ca0d4 | 0x20ca100 | fault 92, propagate 184 | sim | 1 |
| 0x20ca0d8 | 0x20ca100 | fault 88, propagate 176 | sim | 1 |
| 0x20ca0dc | 0x20ca100 | fault 88, propagate 176 | sim | 1 |
| 0x20ca0e0 | 0x20ca100 | fault 212, propagate 424 | sim | 2 |
| 0x20ca0e4 | 0x20ca100 | fault 92, propagate 184 | sim | 1 |
| 0x20ca0e8 | 0x20ca100 | fault 120, propagate 240 | sim | 2 |
| 0x20ca0ec | 0x20ca100 | fault 84, propagate 168 | sim | 2 |
| 0x20ca0f0 | 0x20ca100 | fault 192, propagate 384 | sim | 2 |
| 0x20ca0f4 | 0x20ca100 | fault 192, propagate 384 | sim | 2 |
| 0x20ca0f8 | 0x20ca100 | fault 16, propagate 32 | sim | 2 |
| 0x20ca0fc | 0x20ca100 | fault 20, propagate 40 | sim | 2 |
| 0x20ca100 | 0x20ca100 | fault 184, propagate 368 | sim | 2 |
| 0x20ca190 | 0x20ca190 | propagate 464 | não | 1 |
| 0x20ca1a0 | 0x20ca1a0 | propagate 232 | não | 1 |

## MoveNext por estado de partida

| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | não | ret | -2 | 84 |
| -2 | fault | sim | ret | -2 | 860 |
| -2 | propagate | sim | noreturn_call | inalterado | 1588 |
| -2 | fault | não | ret | -2 | 152 |
| -2 | throw | não | noreturn_call | inalterado | 152 |
| -2 | suspend | não | ret | 2 | 28 |
| -2 | propagate | sim | noreturn_call | 2 | 168 |
| -2 | suspend | não | ret | 1 | 28 |
| -2 | propagate | sim | noreturn_call | 1 | 168 |
| -2 | cut | não | loop_bound | inalterado | 2 |
| -2 | suspend | não | ret | 0 | 4 |
| -2 | propagate | sim | noreturn_call | 0 | 24 |
| -1 | complete | não | ret | -2 | 84 |
| -1 | fault | sim | ret | -2 | 860 |
| -1 | propagate | sim | noreturn_call | inalterado | 1588 |
| -1 | fault | não | ret | -2 | 152 |
| -1 | throw | não | noreturn_call | inalterado | 152 |
| -1 | suspend | não | ret | 2 | 28 |
| -1 | propagate | sim | noreturn_call | 2 | 168 |
| -1 | suspend | não | ret | 1 | 28 |
| -1 | propagate | sim | noreturn_call | 1 | 168 |
| -1 | cut | não | loop_bound | inalterado | 2 |
| -1 | suspend | não | ret | 0 | 4 |
| -1 | propagate | sim | noreturn_call | 0 | 24 |
| 0 | complete | não | ret | -2 | 84 |
| 0 | fault | sim | ret | -2 | 900 |
| 0 | propagate | sim | noreturn_call | -1 | 1680 |
| 0 | fault | não | ret | -2 | 144 |
| 0 | throw | não | noreturn_call | -1 | 144 |
| 0 | suspend | não | ret | 2 | 28 |
| 0 | propagate | sim | noreturn_call | 2 | 168 |
| 0 | suspend | não | ret | 1 | 28 |
| 0 | propagate | sim | noreturn_call | 1 | 168 |
| 0 | cut | não | loop_bound | -1 | 2 |
| 1 | complete | não | ret | -2 | 8 |
| 1 | fault | sim | ret | -2 | 108 |
| 1 | propagate | sim | noreturn_call | -1 | 210 |
| 1 | fault | não | ret | -2 | 12 |
| 1 | throw | não | noreturn_call | -1 | 12 |
| 1 | suspend | não | ret | 2 | 4 |
| 1 | propagate | sim | noreturn_call | 2 | 24 |
| 2 | complete | não | ret | -2 | 8 |
| 2 | fault | sim | ret | -2 | 44 |
| 2 | propagate | sim | noreturn_call | -1 | 94 |
| 2 | fault | não | ret | -2 | 4 |
| 2 | throw | não | noreturn_call | -1 | 4 |
| 3 (outro) | complete | não | ret | -2 | 84 |
| 3 (outro) | fault | sim | ret | -2 | 860 |
| 3 (outro) | propagate | sim | noreturn_call | inalterado | 1588 |
| 3 (outro) | fault | não | ret | -2 | 152 |
| 3 (outro) | throw | não | noreturn_call | inalterado | 152 |
| 3 (outro) | suspend | não | ret | 2 | 28 |
| 3 (outro) | propagate | sim | noreturn_call | 2 | 168 |
| 3 (outro) | suspend | não | ret | 1 | 28 |
| 3 (outro) | propagate | sim | noreturn_call | 1 | 168 |
| 3 (outro) | cut | não | loop_bound | inalterado | 2 |
| 3 (outro) | suspend | não | ret | 0 | 4 |
| 3 (outro) | propagate | sim | noreturn_call | 0 | 24 |

## Conferência

- Lote 04: `MoveNext` no mesmo endereço (sim); o desconhecido bloqueante era U1 (exception_regions), que a tabela acima responde para o mapa trecho→tratador.
- Censo: alcança 279 instruções; a caminhada executou 301 (279 do censo, 22 fora dele, nos tratadores).

## Desconhecidos

- E1: se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a aresta de exceção, sem olhar o método chamado
- E2: resultado da checagem de tipo em tempo de execução no tratador (os dois lados são seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada
- E3: a aresta de exceção é tomada uma vez por tratador em cada caminho

**evidence_for_review**: mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
