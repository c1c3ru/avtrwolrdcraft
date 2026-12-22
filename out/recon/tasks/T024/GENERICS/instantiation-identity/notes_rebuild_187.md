# T024/GENERICS/instantiation-identity: reconstrução com os entregáveis versionados (#187)

O registro voltou para pendente porque `generic_method_functions.jsonl` e `method_specs_identity.jsonl`, que a aceitação exige, nunca foram versionados. Esta reconstrução gera os dois a partir do `libil2cpp.so` e do `global-metadata.dat` fixados (`tools/recon_t024_generics_identity.py`).

## Contagens

| Contagem | Agora | Registro |
|---|---:|---:|
| generic_method_functions_total | 75923 | 75923 |
| method_specs_total | 97827 | 97827 |
| method_specs_with_direct_row | 75923 | 75923 |
| method_specs_without_direct_row | 21904 | 21904 |
| method_specs_with_class_inst | 80824 | 80824 |
| method_specs_with_method_inst | 18468 | 18468 |
| method_specs_pointer_direct | 75682 | 75682 |
| method_specs_pointer_shared_canonical | 13719 | 13691 |
| method_specs_pointer_unknown_null_pointer | 243 | 243 |
| method_specs_without_pointer | 8426 | 8454 |

Todas iguais: **não**. Sem ponteiro, por motivo: argumentos não canonizáveis 7021, sem instância registrada 1162, ponteiro nulo 243. Conflitos de canonização: 0.

## Onde diverge do registro

| Contagem | Agora | Registro |
|---|---:|---:|
| generic_insts_total | 9494 | 9494 |
| generic_insts_argc_1 | 5834 | 5834 |
| generic_insts_argc_2 | 3033 | 3033 |
| generic_insts_argc_3 | 262 | 262 |
| generic_insts_argc_4plus | 365 | 365 |
| arg_sharing_reference | 4480 | 4477 |
| arg_sharing_value | 6477 | 6694 |
| arg_sharing_unknown | 3907 | 3693 |
| pointer_unknown_not_canonicalizable | 7021 | 7021 |
| pointer_unknown_no_registered_instance | 1162 | 1190 |

Divergência 1, specs: 28 specs que o registro deixou como "sem instância registrada" encontram aqui uma linha canônica com a mesma chave de compartilhamento. O gerador do registro (`child2_generics_identity.py`) não está no repositório, então não dá para comparar spec por spec; os 28 não podem ser nomeados. A regra usada aqui está escrita no código: um tipo por referência vira `('ref',)` mesmo que contenha VAR/MVAR por dentro (por exemplo `T[]` ou `IList<T>`), porque em tempo de execução ele é sempre referência; o registro pode ter tratado alguns desses casos de outro jeito.

Divergência 2, argumentos: 214 argumentos que são tipos por valor genéricos com VAR/MVAR por dentro ficam aqui como não canonizáveis; o registro os contou como "valor". Mais 3 argumentos contados aqui como referência o registro contou como valor. Isso só muda a contagem de argumentos, não as 7.021 specs não canonizáveis, que batem.

## Junções já provadas

7 de 7 conferem:

- spec 90082 → canônico 31746 (esperado 31746), ponteiro 0x2b5a3bc (esperado 0x2b5a3bc).
- spec 90084 → canônico 31753 (esperado 31753), ponteiro 0x2b5b5a0 (esperado 0x2b5b5a0).
- spec 90086 → canônico 31759 (esperado 31759), ponteiro 0x2b5aab0 (esperado 0x2b5aab0).
- spec 86334 → canônico 15142 (esperado 15142), ponteiro 0x28f3898 (esperado 0x28f3898).
- spec 86341 → canônico 15252 (esperado 15252), ponteiro 0x28f9eec (esperado 0x28f9eec).
- campo PWC.Multiplayer.MPManager.<IsMultiplayerGame>k__BackingField (índice 16360, token 0x4003fe9) no deslocamento 0.
- campo PWC.GameSceneManager._availableSceneNames (índice 15270, token 0x4003ba7) no deslocamento 72.

## Como

- MetadataRegistration em 0x40d10c0; CodeRegistration (genericMethodPointersCount) em 0x3f9a2e0. Ponteiros pelas relocações `R_AARCH64_RELATIVE`.
- `Il2CppType` (16 bytes: dado, tipo em +10, `byref` no bit 5 de +11); `Il2CppGenericClass` +0 é ponteiro para o tipo da definição, +8 a instância de classe.
- Compartilhamento estático: tipo por referência vira `('ref',)`; tipo por valor fica pelo typedef e pelos argumentos; VAR, MVAR, PTR, FNPTR e byref não são canonizáveis.

## Limites

Se o compartilhamento em tempo de execução é igual ao estático não é observável aqui (`T024/generic_sharing_correctness_unknown`). Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até revisão independente.
