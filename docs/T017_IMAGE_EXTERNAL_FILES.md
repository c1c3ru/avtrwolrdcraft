# T017: arquivos externos referenciados pelas imagens da interface

Parte da #97. Amplia o recorte de dois níveis dos PRs #252 e #253:
cruza todo o dump versionado de `UnityEngine.UI.Image` com a ordem
dos externos nos 253 contratos T042 compatíveis com o diretório T014.
O vínculo exige caminho exato e único no diretório do datapack.
O relatório registra os hashes dos insumos e o resumo por arquivo.

Dos **63.395 registros** em 260 arquivos do dump, 45.659 ponteiros
externos têm caminho exato no datapack; 10.953 são locais ao arquivo
de origem e não foram resolvidos; 6.734 são nulos; outros 49 são
externos sem tabela T042 no arquivo de origem. Há registros de Image
em 250 dos 253 arquivos com contrato T042; os três sem registros
não são tratados como prova de ausência de imagens.

| Destino externo | Referências | PathIDs distintos |
| --- | ---: | ---: |
| `sharedassets5.assets` | 38.818 | 76 |
| `resources.assets` | 3.582 | 76 |
| `sharedassets4.assets` | 2.785 | 22 |

Os três concentram 45.185 das 45.659 referências externas com destino
mapeado, distribuídas ao todo por 19 arquivos. O melhor próximo recorte
é verificar os 76 PathIDs de `sharedassets5.assets` diretamente na
tabela de objetos. Este levantamento confirma caminhos, não a classe
dos objetos, a presença de imagens na tela ou a execução no Android.

## Reproduzir

```sh
python tools/reconcile_image_external_files.py --output reports/recon/t017_image_external_files.json --check
python -m unittest discover -s tools -p 'test_reconcile_image_external_files.py'
```
