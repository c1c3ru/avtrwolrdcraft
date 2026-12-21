# T023/FIELD_OFFSETS/dictionary: refeito com o dicionário versionado (#187)

A Onda A (2026-12-20) não versionou o `field_offsets.jsonl`, e a re-revisão da
#187 devolveu o registro para `pending`. Esta versão refaz o entregável no
repositório. Os arquivos da Onda A ficam como
`result_onda_a_2026-12-20.json` e `notes_onda_a_2026-12-20.md`, com os
pareceres `review*`/`rereview*` daquela rodada.

- Gerador: `build_field_offsets.py` (sem dependências; `--check` falha se o
  JSONL ou o `result.json` versionados mudarem).
- Testes: `test_build_field_offsets.py`
  (`python3 -m unittest discover -s <esta pasta> -p 'test_*.py'`).
- Entradas: `out/cpp2il/DiffableCs` e o par `libil2cpp.so`/`global-metadata.dat`
  de T021/PAIR (hashes conferidos no `result.json`).

## Resultado

- 11.413 arquivos, 19.377.262 bytes, 4.197 do Assembly-CSharp: iguais à
  acceptance. 16.859 tipos declarados, igual ao número de typeDefs.
- `field_offsets.jsonl`: 73.078 entradas, cada uma com tipo, campo, tipo do
  campo, modificadores, offset, classificação e arquivo/linha do `.cs`.
- Por classificação: instance real 42.159; instance-zero-placeholder 1.687;
  const-placeholder 22.447; static-block 6.761 (inclui 395 linhas
  `Has Field RVA`); thread-static-block 21; unknown-sentinel 3. Nenhum 0x0
  fora do primeiro campo de struct é dado como offset real.
- Diferença com a Onda A explicada: ela contou 72.682. A diferença é de 395
  linhas `Has Field RVA`, que ela não incluía, mais 1 constante string de
  várias linhas (`UIFakeStore.EnvironmentDescriptionPostfix`), que ela não
  listou entre as 3. As outras categorias batem número a número.

## Verificação contra o binário

A tabela `MetadataRegistration.fieldOffsets` foi lida do `libil2cpp.so` e
comparada entrada a entrada: 72.620 das 73.078 entradas comparadas, 64.833
iguais, 7.787 iguais com a base +0x10 de struct, **0 divergências**. Ficaram
fora 458 entradas de 191 tipos sem typeDef único (176 com candidatos de
offsets diferentes, 15 sem candidato); estão listadas no `result.json`.

## Na fila

A tarefa segue `pending`. A fila não deixa fazer `claim`, porque as
dependências T021 e T022 estão pendentes, e o `done` exige revisão
independente. Esta entrega não foi revisada por outra pessoa ou sessão.
