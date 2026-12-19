# T017: referências externas fora dos contratos de cena

Continua o [censo de UI.Image](T017_IMAGE_EXTERNAL_FILES.md) da #97.
As 49 referências que o censo não conseguiu mapear vinham de oito
arquivos de recursos, não dos níveis cobertos pelos contratos T042.
Este recorte usa a tabela externa dos próprios arquivos de origem,
lida diretamente do datapack verificado. Confere também que cada
PathID de origem do dump corresponde a um MonoBehaviour na tabela.

| Destino confirmado | Referências a Sprite |
| --- | ---: |
| `resources.assets` | 47 |
| `sharedassets4.assets` | 2 |
| Total | 49 |

Os 49 alvos existem e são da classe Sprite. Com os recortes anteriores,
as evidências cobrem **45.708 referências externas não nulas** do dump.
Isso não verifica os 10.953 ponteiros locais, não transforma 6.734
ponteiros nulos em falhas e não demonstra exibição em Unity/Android.
A leitura usa os ponteiros do dump e as tabelas dos arquivos; não
decodifica imagens nem altera a fila.

## Reproduzir

Instale `tools/requirements-avatar.txt` e use o membro já extraído do
split T001, com espaço temporário para `resources.assets` (328 MB).

```sh
python tools/reconcile_image_unmapped_origins.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_image_unmapped_origins.json --check
python -m unittest discover -s tools -p 'test_reconcile_image*.py'
```
