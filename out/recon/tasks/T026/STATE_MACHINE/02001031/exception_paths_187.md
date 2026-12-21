# T026/STATE_MACHINE/02001031: regiões de exceção (#187)

- Máquina async `<AllocateHost>d__33` de `PWC.Multiplayer.MPHost`; `MoveNext` em 0x20c9344.
- FDE 0x20c9344–0x20c9778 (igual à janela do método).
- 27 entradas na tabela de chamadas, 22 protegidas, 19 tratadores; tipos capturados: `...`, `22Il2CppExceptionWrapper`.
- 17 de 17 landing pads que capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam a `SetException` em algum caminho. Os outros: 0x20c9764 (cleanup); 0x20c9774 (catch:...) (a limpeza e o `catch (...)` que protegem o próprio tratador).

## Trecho protegido → tratador

| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |
|---|---|---|---|---:|
| 0x20c942c–0x20c9444 | 0x20c96c4 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9450–0x20c9464 | 0x20c96c8 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c946c–0x20c9474 | 0x20c96a8 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c94b8–0x20c9500 | 0x20c96d4 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9510–0x20c9514 | 0x20c96a0 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9524–0x20c952c | 0x20c969c | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9540–0x20c9548 | 0x20c96c0 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9554–0x20c955c | 0x20c96cc | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9578–0x20c9584 | 0x20c96b8 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c959c–0x20c95c4 | 0x20c96d0 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c95c8–0x20c95d4 | 0x20c96b0 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c95e8–0x20c95f4 | 0x20c96ac | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9634–0x20c963c | 0x20c9694 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9648–0x20c9668 | 0x20c9698 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9680–0x20c9684 | 0x20c96cc | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9684–0x20c9688 | 0x20c96bc | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9688–0x20c968c | 0x20c96b4 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c968c–0x20c9690 | 0x20c96a4 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9690–0x20c9694 | 0x20c96d4 | 0x20c96d4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c96ec–0x20c9704 | 0x20c9764 | 0x20c9764 | cleanup | 0 |
| 0x20c9754–0x20c9764 | 0x20c9764 | 0x20c9764 | cleanup | 0 |
| 0x20c9768–0x20c976c | 0x20c9774 | 0x20c9774 | catch `...` | 2 |

## Onde termina a exceção recebida por cada landing pad

Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; `propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas dentro do próprio tratador.

| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |
|---|---|---|---|---:|
| 0x20c9694 | 0x20c96d4 | fault 112, propagate 224 | sim | 1 |
| 0x20c9698 | 0x20c96d4 | fault 224, propagate 448 | sim | 2 |
| 0x20c969c | 0x20c96d4 | fault 112, propagate 224 | sim | 1 |
| 0x20c96a0 | 0x20c96d4 | fault 112, propagate 224 | sim | 1 |
| 0x20c96a4 | 0x20c96d4 | fault 364, propagate 728 | sim | 1 |
| 0x20c96a8 | 0x20c96d4 | fault 16, propagate 32 | sim | 1 |
| 0x20c96ac | 0x20c96d4 | fault 232, propagate 464 | sim | 1 |
| 0x20c96b0 | 0x20c96d4 | fault 232, propagate 464 | sim | 1 |
| 0x20c96b4 | 0x20c96d4 | fault 348, propagate 696 | sim | 1 |
| 0x20c96b8 | 0x20c96d4 | fault 116, propagate 232 | sim | 1 |
| 0x20c96bc | 0x20c96d4 | fault 232, propagate 464 | sim | 1 |
| 0x20c96c0 | 0x20c96d4 | fault 116, propagate 232 | sim | 1 |
| 0x20c96c4 | 0x20c96d4 | fault 16, propagate 32 | sim | 2 |
| 0x20c96c8 | 0x20c96d4 | fault 16, propagate 32 | sim | 1 |
| 0x20c96cc | 0x20c96d4 | fault 232, propagate 464 | sim | 2 |
| 0x20c96d0 | 0x20c96d4 | fault 116, propagate 232 | sim | 1 |
| 0x20c96d4 | 0x20c96d4 | fault 140, propagate 280 | sim | 3 |
| 0x20c9764 | 0x20c9764 | propagate 476 | não | 1 |
| 0x20c9774 | 0x20c9774 | propagate 238 | não | 1 |

## MoveNext por estado de partida

| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | não | ret | -2 | 112 |
| -2 | fault | sim | ret | -2 | 1328 |
| -2 | propagate | sim | noreturn_call | inalterado | 2668 |
| -2 | fault | não | ret | -2 | 232 |
| -2 | throw | não | noreturn_call | inalterado | 232 |
| -2 | suspend | não | ret | 0 | 56 |
| -2 | propagate | sim | noreturn_call | 0 | 336 |
| -2 | cut | não | loop_bound | inalterado | 4 |
| -1 | complete | não | ret | -2 | 112 |
| -1 | fault | sim | ret | -2 | 1328 |
| -1 | propagate | sim | noreturn_call | inalterado | 2668 |
| -1 | fault | não | ret | -2 | 232 |
| -1 | throw | não | noreturn_call | inalterado | 232 |
| -1 | suspend | não | ret | 0 | 56 |
| -1 | propagate | sim | noreturn_call | 0 | 336 |
| -1 | cut | não | loop_bound | inalterado | 4 |
| 0 | complete | não | ret | -2 | 8 |
| 0 | fault | sim | ret | -2 | 80 |
| 0 | propagate | sim | noreturn_call | -1 | 178 |
| 0 | fault | não | ret | -2 | 12 |
| 0 | throw | não | noreturn_call | -1 | 12 |
| 1 (outro) | complete | não | ret | -2 | 112 |
| 1 (outro) | fault | sim | ret | -2 | 1328 |
| 1 (outro) | propagate | sim | noreturn_call | inalterado | 2668 |
| 1 (outro) | fault | não | ret | -2 | 232 |
| 1 (outro) | throw | não | noreturn_call | inalterado | 232 |
| 1 (outro) | suspend | não | ret | 0 | 56 |
| 1 (outro) | propagate | sim | noreturn_call | 0 | 336 |
| 1 (outro) | cut | não | loop_bound | inalterado | 4 |

## Conferência

- Lote 04: `MoveNext` no mesmo endereço (sim); o desconhecido bloqueante era U5 (exception_regions), que a tabela acima responde para o mapa trecho→tratador.
- Censo: alcança 254 instruções; a caminhada executou 269 (254 do censo, 15 fora dele, nos tratadores).

## Desconhecidos

- E1: se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a aresta de exceção, sem olhar o método chamado
- E2: resultado da checagem de tipo em tempo de execução no tratador (os dois lados são seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada
- E3: a aresta de exceção é tomada uma vez por tratador em cada caminho

**evidence_for_review**: mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
