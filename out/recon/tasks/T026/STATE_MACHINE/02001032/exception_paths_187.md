# T026/STATE_MACHINE/02001032: regiões de exceção (#187)

- Máquina async `<GetJoinCode>d__35` de `PWC.Multiplayer.MPHost`; `MoveNext` em 0x20c97e0.
- FDE 0x20c97e0–0x20c9c74 (igual à janela do método).
- 31 entradas na tabela de chamadas, 24 protegidas, 20 tratadores; tipos capturados: `...`, `22Il2CppExceptionWrapper`.
- 18 de 18 landing pads que capturam exceção gerenciada (`Il2CppExceptionWrapper`) chegam ao fim com estado -2 pela chamada do builder genérico, sem nome no índice (não dá para separar `SetException` de `SetResult`) em algum caminho. Os outros: 0x20c9c60 (cleanup); 0x20c9c70 (catch:...) (a limpeza e o `catch (...)` que protegem o próprio tratador).

## Trecho protegido → tratador

| Trecho | Landing pad | Tratador comum | Ações | Seletor gerenciado |
|---|---|---|---|---:|
| 0x20c98ac–0x20c98c4 | 0x20c9aa8 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c98c4–0x20c98cc | 0x20c9aa0 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c991c–0x20c9968 | 0x20c9ab8 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9978–0x20c997c | 0x20c9a90 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c998c–0x20c9994 | 0x20c9a8c | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c99a8–0x20c99ac | 0x20c9aa4 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c99bc–0x20c99e8 | 0x20c9ab4 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a2c–0x20c9a34 | 0x20c9a84 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a40–0x20c9a60 | 0x20c9a88 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a74–0x20c9a78 | 0x20c9a9c | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a78–0x20c9a7c | 0x20c9a98 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a7c–0x20c9a80 | 0x20c9a94 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9a80–0x20c9a84 | 0x20c9ab8 | 0x20c9ab8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9ad4–0x20c9aec | 0x20c9bb0 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9af4–0x20c9af8 | 0x20c9ba8 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9b04–0x20c9b0c | 0x20c9ba0 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9b18–0x20c9b20 | 0x20c9b9c | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9b24–0x20c9b6c | 0x20c9bc4 | 0x20c9bc4 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9b84–0x20c9b94 | 0x20c9bb0 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9b98–0x20c9b9c | 0x20c9ba4 | 0x20c9bc8 | catch `22Il2CppExceptionWrapper`, cleanup | 1 |
| 0x20c9bb8–0x20c9bbc | 0x20c9c70 | 0x20c9c70 | catch `...` | 2 |
| 0x20c9bdc–0x20c9bf4 | 0x20c9c60 | 0x20c9c60 | cleanup | 0 |
| 0x20c9c50–0x20c9c60 | 0x20c9c60 | 0x20c9c60 | cleanup | 0 |
| 0x20c9c64–0x20c9c68 | 0x20c9c70 | 0x20c9c70 | catch `...` | 2 |

## Onde termina a exceção recebida por cada landing pad

Contagem de caminhos pelo primeiro landing pad tomado. `fault` = chega a `SetException`; `propagate` = termina numa chamada sem retorno (relançar com `__cxa_throw`, retomar o desenrolar, terminar), o que inclui o lado falso da checagem de tipo e exceções lançadas dentro do próprio tratador.

| Landing pad | Tratador comum | Desfechos (caminhos) | Chega a SetException | Chamadas que lançam |
|---|---|---|---|---:|
| 0x20c9a84 | 0x20c9ab8 | end_unnamed 1008, propagate 1680 | sim | 1 |
| 0x20c9a88 | 0x20c9ab8 | end_unnamed 2016, propagate 3360 | sim | 2 |
| 0x20c9a8c | 0x20c9ab8 | end_unnamed 1008, propagate 1680 | sim | 1 |
| 0x20c9a90 | 0x20c9ab8 | end_unnamed 1008, propagate 1680 | sim | 1 |
| 0x20c9a94 | 0x20c9ab8 | end_unnamed 432, propagate 720 | sim | 1 |
| 0x20c9a98 | 0x20c9ab8 | end_unnamed 288, propagate 480 | sim | 1 |
| 0x20c9a9c | 0x20c9ab8 | end_unnamed 144, propagate 240 | sim | 1 |
| 0x20c9aa0 | 0x20c9ab8 | end_unnamed 144, propagate 240 | sim | 1 |
| 0x20c9aa4 | 0x20c9ab8 | end_unnamed 1044, propagate 1740 | sim | 1 |
| 0x20c9aa8 | 0x20c9bc8 | end_unnamed 16, propagate 32 | sim | 2 |
| 0x20c9ab4 | 0x20c9ab8 | end_unnamed 1044, propagate 1740 | sim | 1 |
| 0x20c9ab8 | 0x20c9ab8 | end_unnamed 1440, propagate 2400 | sim | 3 |
| 0x20c9b9c | 0x20c9bc8 | end_unnamed 160, propagate 320 | sim | 1 |
| 0x20c9ba0 | 0x20c9bc8 | end_unnamed 160, propagate 320 | sim | 1 |
| 0x20c9ba4 | 0x20c9bc8 | end_unnamed 160, propagate 320 | sim | 1 |
| 0x20c9ba8 | 0x20c9bc8 | end_unnamed 160, propagate 320 | sim | 1 |
| 0x20c9bb0 | 0x20c9bc8 | end_unnamed 160, propagate 240 | sim | 1 |
| 0x20c9bc4 | 0x20c9bc4 | end_unnamed 160, propagate 320 | sim | 1 |
| 0x20c9c60 | 0x20c9c60 | propagate 320 | não | 1 |
| 0x20c9c70 | 0x20c9c70 | propagate 240 | não | 1 |

## MoveNext por estado de partida

| Estado | Desfecho | Via exceção | Fim | Estado depois | Caminhos |
|---|---|---|---|---|---:|
| -2 | end_unnamed | não | ret | -2 | 432 |
| -2 | end_unnamed | sim | ret | -2 | 5240 |
| -2 | propagate | sim | noreturn_call | inalterado | 6616 |
| -2 | suspend | não | ret | 0 | 56 |
| -2 | propagate | sim | noreturn_call | 0 | 2520 |
| -2 | throw | não | noreturn_call | inalterado | 200 |
| -2 | cut | não | loop_bound | inalterado | 4 |
| -1 | end_unnamed | não | ret | -2 | 432 |
| -1 | end_unnamed | sim | ret | -2 | 5240 |
| -1 | propagate | sim | noreturn_call | inalterado | 6616 |
| -1 | suspend | não | ret | 0 | 56 |
| -1 | propagate | sim | noreturn_call | 0 | 2520 |
| -1 | throw | não | noreturn_call | inalterado | 200 |
| -1 | cut | não | loop_bound | inalterado | 4 |
| 0 | end_unnamed | não | ret | -2 | 8 |
| 0 | end_unnamed | sim | ret | -2 | 72 |
| 0 | propagate | sim | noreturn_call | -1 | 120 |
| 1 (outro) | end_unnamed | não | ret | -2 | 432 |
| 1 (outro) | end_unnamed | sim | ret | -2 | 5240 |
| 1 (outro) | propagate | sim | noreturn_call | inalterado | 6616 |
| 1 (outro) | suspend | não | ret | 0 | 56 |
| 1 (outro) | propagate | sim | noreturn_call | 0 | 2520 |
| 1 (outro) | throw | não | noreturn_call | inalterado | 200 |
| 1 (outro) | cut | não | loop_bound | inalterado | 4 |

## Conferência

- Lote 04: `MoveNext` no mesmo endereço (sim); o desconhecido bloqueante era U5 (exception_regions), que a tabela acima responde para o mapa trecho→tratador.
- Censo: alcança 274 instruções; a caminhada executou 293 (274 do censo, 19 fora dele, nos tratadores).

## Desconhecidos

- E1: se cada chamada de fato lança: toda chamada dentro de um trecho protegido ganha a aresta de exceção, sem olhar o método chamado
- E2: resultado da checagem de tipo em tempo de execução no tratador (os dois lados são seguidos); exceção C++ que não seja Il2CppExceptionWrapper não é modelada
- E3: a aresta de exceção é tomada uma vez por tratador em cada caminho

**evidence_for_review**: mapa trecho→tratador lido da tabela de exceções e caminhos com as arestas de exceção; não certifica ciclo de vida nem o aceite do pai T026. A tarefa segue `pending` na fila.
