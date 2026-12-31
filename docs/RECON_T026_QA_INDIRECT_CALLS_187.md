# T026 lote 27, P3: as chamadas indiretas das 10 máquinas de QA (#187)

Ferramenta: `tools/recon_t026_qa_indirect_calls.py` (`--check` falha se as
saídas versionadas mudarem). Testes: `tools/test_recon_t026_qa_indirect_calls.py`.
Saídas: `reports/recon/t026_qa_indirect_calls_187.json` e
`indirect_calls_187.json`/`.md` na pasta de cada máquina.

## O ponto em aberto

Na revisão da exclusão das máquinas de QA (lote 27,
`docs/RECON_T026_BATCH27_EXCLUSION.md`), 10 máquinas `PWC.QA.*` ficaram
parciais no critério P3: havia chamada indireta (`BLR`) sem alvo dentro da
própria janela do `MoveNext`. Esta ferramenta nomeia esses alvos a partir dos
bytes do `libil2cpp.so` fixado, do `global-metadata.dat` e do
`methods.jsonl` canônico.

## Como cada BLR é lido

- **Despacho de interface:** o laço sobre `klass->interfaceOffsets` compara
  com uma classe de interface carregada da GOT. A entrada da GOT aponta para
  um slot de uso de metadados (TypeInfo) que dá a interface. O `add wN, wN, #k`
  do caminho de acerto dá o índice do método. O método é o k-ésimo da
  interface no metadata.
- **Chamada virtual:** `ldr k, [obj]` e depois `ldr/ldp t, .., [k, #off]`
  dão o slot `(off - 0x138) / 16`. O receptor é achado por uma fatia linear
  para trás: campo da máquina (dicionário T023) ou retorno de uma chamada com
  nome. O método é o slot da tabela virtual do tipo estático no metadata.
- **Invocação de delegate:** `ldr t, [d, #0x18]` com `ldr x0, [d, #0x40]`.
  A ferramenta dá o campo do delegate e o tipo declarado. O método ligado vem
  de quem cria a máquina; o P4 do lote 27 já mostrou que esses chamadores são
  de `PWC.QA`.

O método nomeado é o da declaração. A classe em tempo de execução pode
sobrescrevê-lo.

## Resultado

**33 BLR nas 10 máquinas; 21 com alvo nomeado.**

| Tipo | BLR | Nomeados |
|---|---:|---:|
| Interface | 18 | 16 |
| Delegate | 6 | 5 |
| Virtual | 9 | 0 |

Em 6 máquinas todos os BLR ficaram nomeados: `020013a0`, `020013ad`,
`020013b0`, `020013cb`, `020013cd` e `020013d2`.

| Máquina | Nomeados |
|---|---:|
| `02001388` LevelQAManager `<Init>d__7` | 0 de 7 |
| `020013a0` QAAutoPlayLevel `<ClickOnRandomCharacterContactButton>d__12` | 1 de 1 |
| `020013ad` QAAutoPlayLevel `<DragRandomCharacterFromPhone>d__13` | 1 de 1 |
| `020013af` QAAutoPlayLevel `<DragVisibleLevelItemsToRandomConsumers>d__24` | 3 de 6 |
| `020013b0` QAAutoPlayLevel `<DragVisibleLevelItemsToRandomDragActionConsumers>d__23` | 4 de 4 |
| `020013cb` QAAutoPlayUtils `<MoveCamera>d__3` | 1 de 1 |
| `020013cd` QAAutoPlayUtils `<WaitFor>d__5` | 1 de 1 |
| `020013d2` QAAutoPlayWorld `<RunCoroutine>d__5` | 1 de 1 |
| `020013eb` RTALevelsTester `<GetAllCachedLevelTypesAsync>d__8` | 8 de 9 |
| `02001419` RTATasksUtils `<<WaitUntilAsync>g__CheckPredicates\|0>d` | 1 de 2 |

Os alvos nomeados são:
- métodos de interface do .NET: `IEnumerator.MoveNext`/`get_Current` e
  `IDisposable.Dispose`;
- `IPointerClickHandler.OnPointerClick` da Unity;
- interfaces do jogo, como `PWC.Level.ILevelConsumer.GetTransform`,
  `ILevelEater.GetMouthTransform` e `ILevelDragActionItemHandler.get_DragActionHandler`;
- delegates `Func<Boolean>`, `Action` e `Action<LevelCharacter>`.

Chamar o jogo a partir do QA é a direção que o P1 já aceita. Nenhuma chamada
nomeada inscreve código de QA em evento do jogo.

## O que ficou sem alvo (12)

- **Virtuais (9):** os 7 de `02001388` e 2 de `020013af`. O receptor é uma
  variável local guardada na pilha (struct de closure da função local
  `<Init>g__…`) ou chega por um caminho que a fatia linear não segue.
- **Interfaces (2):** um caso em `020013af` e um em `020013eb`, em que o laço
  de interfaces não foi achado pela varredura.
- **Delegate (1):** um caso em `02001419`, em que o registro do delegate vem
  de um ponto que a fatia linear não alcança.

## Limites

A fatia é linear, para trás, sem seguir desvios. Uma origem achada assim é a
última escrita no texto, não uma prova de todos os caminhos. A fila não muda:
cabe à revisão decidir se nomear o alvo na declaração basta para o P3.

O `--check` de `tools/recon_t026_exclusion_review.py` já falha na main antes
desta mudança, porque os `result.json` do lote 25 sobrescreveram as saídas
dele. Isso não é tocado aqui.

Evidência STATIC, `game_executed=false`.

## Conferência

```
python3 tools/recon_t026_qa_indirect_calls.py --check
python3 -m pytest -q tools/test_recon_t026_qa_indirect_calls.py
```
