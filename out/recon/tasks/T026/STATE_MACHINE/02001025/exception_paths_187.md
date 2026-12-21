# T026/STATE_MACHINE/02001025: regiões de exceção (#187)

- Máquina async `<JoinHost>d__17` de `PWC.Multiplayer.MPClient`; `MoveNext` em 0x20c4d9c.
- FDE 0x20c4d9c–0x20c53c0 (igual à janela do método).
- 40 entradas na tabela de chamadas, 33 protegidas, 26 tratadores; tipos capturados: `...`, `22Il2CppExceptionWrapper`.
- 24 de 24 landing pads que capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam a `SetException` em algum caminho. Os outros: 0x20c53ac (cleanup); 0x20c53bc (catch:...) (a limpeza e o `catch (...)` que protegem o próprio tratador).

## Trecho protegido → tratador

| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |
|---|---|---|---|---:|
| 0x20c4e78–0x20c4e80 | 0x20c5198 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4e98–0x20c4f58 | 0x20c5330 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4f5c–0x20c4f64 | 0x20c5184 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4fa8–0x20c4fd8 | 0x20c51a4 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4fe8–0x20c4fec | 0x20c517c | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c4ffc–0x20c5004 | 0x20c5178 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5018–0x20c5020 | 0x20c51a0 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c502c–0x20c5034 | 0x20c51b0 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5044–0x20c5054 | 0x20c5194 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5060–0x20c5090 | 0x20c51ac | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5090–0x20c5098 | 0x20c5190 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5098–0x20c50a0 | 0x20c518c | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c50a8–0x20c50b0 | 0x20c5188 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c50c4–0x20c5100 | 0x20c519c | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5138–0x20c5140 | 0x20c5174 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5150–0x20c515c | 0x20c5170 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5160–0x20c5164 | 0x20c51a8 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5164–0x20c5168 | 0x20c51b0 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5168–0x20c516c | 0x20c5180 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c516c–0x20c5170 | 0x20c51a4 | 0x20c51b0 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c51cc–0x20c51e4 | 0x20c531c | 0x20c5338 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c51ec–0x20c51f0 | 0x20c5318 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5210–0x20c5254 | 0x20c5330 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c525c–0x20c5264 | 0x20c5310 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5270–0x20c5278 | 0x20c530c | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c527c–0x20c52c4 | 0x20c532c | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c52d8–0x20c52e0 | 0x20c5330 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c52f4–0x20c5304 | 0x20c531c | 0x20c5338 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5308–0x20c530c | 0x20c5314 | 0x20c5330 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c5324–0x20c5328 | 0x20c53bc | 0x20c53bc | catch `...` | 2 |
| 0x20c534c–0x20c5364 | 0x20c53ac | 0x20c53ac | cleanup | 0 |
| 0x20c539c–0x20c53ac | 0x20c53ac | 0x20c53ac | cleanup | 0 |
| 0x20c53b0–0x20c53b4 | 0x20c53bc | 0x20c53bc | catch `...` | 2 |

## Onde termina a exceção recebida por cada landing pad

Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; `propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas dentro do próprio tratador.

| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |
|---|---|---|---|---:|
| 0x20c5170 | 0x20c51b0 | complete 336, fault 448, propagate 1848 | sim | 1 |
| 0x20c5174 | 0x20c51b0 | complete 336, fault 448, propagate 1848 | sim | 1 |
| 0x20c5178 | 0x20c51b0 | complete 336, fault 448, propagate 1848 | sim | 1 |
| 0x20c517c | 0x20c51b0 | complete 336, fault 448, propagate 1848 | sim | 1 |
| 0x20c5180 | 0x20c51b0 | complete 456, fault 608, propagate 2508 | sim | 1 |
| 0x20c5184 | 0x20c51b0 | complete 48, fault 64, propagate 264 | sim | 1 |
| 0x20c5188 | 0x20c51b0 | complete 720, fault 960, propagate 3960 | sim | 1 |
| 0x20c518c | 0x20c51b0 | complete 720, fault 960, propagate 3960 | sim | 1 |
| 0x20c5190 | 0x20c51b0 | complete 720, fault 960, propagate 3960 | sim | 1 |
| 0x20c5194 | 0x20c51b0 | complete 360, fault 480, propagate 1980 | sim | 1 |
| 0x20c5198 | 0x20c5330 | fault 4, propagate 16 | sim | 1 |
| 0x20c519c | 0x20c51b0 | complete 1080, fault 1440, propagate 5940 | sim | 2 |
| 0x20c51a0 | 0x20c51b0 | complete 360, fault 480, propagate 1980 | sim | 1 |
| 0x20c51a4 | 0x20c51b0 | complete 456, fault 608, propagate 2508 | sim | 3 |
| 0x20c51a8 | 0x20c5330 | fault 4, propagate 16 | sim | 1 |
| 0x20c51ac | 0x20c51b0 | complete 360, fault 480, propagate 1980 | sim | 1 |
| 0x20c51b0 | 0x20c51b0 | complete 768, fault 1024, propagate 4224 | sim | 2 |
| 0x20c530c | 0x20c5330 | fault 198, propagate 792 | sim | 1 |
| 0x20c5310 | 0x20c5330 | fault 198, propagate 792 | sim | 1 |
| 0x20c5314 | 0x20c5330 | fault 66, propagate 264 | sim | 1 |
| 0x20c5318 | 0x20c5330 | fault 66, propagate 264 | sim | 1 |
| 0x20c531c | 0x20c5338 | fault 66, propagate 198 | sim | 1 |
| 0x20c532c | 0x20c5330 | fault 198, propagate 792 | sim | 1 |
| 0x20c5330 | 0x20c5330 | fault 214, propagate 856 | sim | 7 |
| 0x20c53ac | 0x20c53ac | propagate 264 | não | 1 |
| 0x20c53bc | 0x20c53bc | propagate 198 | não | 1 |

## MoveNext por estado de partida

| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |
|---|---|---|---|---|---:|
| -2 | complete | não | ret | -2 | 484 |
| -2 | fault | sim | ret | -2 | 5164 |
| -2 | propagate | sim | noreturn_call | inalterado | 19584 |
| -2 | complete | sim | ret | -2 | 3504 |
| -2 | fault | não | ret | -2 | 64 |
| -2 | throw | não | noreturn_call | inalterado | 160 |
| -2 | suspend | não | ret | 0 | 14 |
| -2 | propagate | sim | noreturn_call | 0 | 1848 |
| -2 | cut | não | loop_bound | inalterado | 2 |
| -1 | complete | não | ret | -2 | 484 |
| -1 | fault | sim | ret | -2 | 5164 |
| -1 | propagate | sim | noreturn_call | inalterado | 19584 |
| -1 | complete | sim | ret | -2 | 3504 |
| -1 | fault | não | ret | -2 | 64 |
| -1 | throw | não | noreturn_call | inalterado | 160 |
| -1 | suspend | não | ret | 0 | 14 |
| -1 | propagate | sim | noreturn_call | 0 | 1848 |
| -1 | cut | não | loop_bound | inalterado | 2 |
| 0 | complete | não | ret | -2 | 36 |
| 0 | complete | sim | ret | -2 | 384 |
| 0 | fault | sim | ret | -2 | 542 |
| 0 | propagate | sim | noreturn_call | -1 | 2244 |
| 0 | fault | não | ret | -2 | 4 |
| 0 | throw | não | noreturn_call | -1 | 10 |
| 1 (outro) | complete | não | ret | -2 | 484 |
| 1 (outro) | fault | sim | ret | -2 | 5164 |
| 1 (outro) | propagate | sim | noreturn_call | inalterado | 19584 |
| 1 (outro) | complete | sim | ret | -2 | 3504 |
| 1 (outro) | fault | não | ret | -2 | 64 |
| 1 (outro) | throw | não | noreturn_call | inalterado | 160 |
| 1 (outro) | suspend | não | ret | 0 | 14 |
| 1 (outro) | propagate | sim | noreturn_call | 0 | 1848 |
| 1 (outro) | cut | não | loop_bound | inalterado | 2 |

## Conferência

- Lote 04: `MoveNext` no mesmo endereço (sim); o desconhecido bloqueante era U5 (exception_regions), que a tabela acima responde para o mapa trecho→tratador.
- Censo: alcança 370 instruções; a caminhada executou 393 (370 do censo, 23 fora dele, nos tratadores).

## Desconhecidos

- E1: se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a aresta de exceção, sem olhar o método chamado
- E2: resultado da checagem de tipo em tempo de execução no tratador (os dois lados são seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada
- E3: a aresta de exceção é tomada uma vez por tratador em cada caminho

**evidence_for_review**: mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
