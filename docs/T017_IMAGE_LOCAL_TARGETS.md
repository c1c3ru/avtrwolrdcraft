# T017: alvos locais das imagens da interface

Continuação do [censo de UI.Image](T017_IMAGE_EXTERNAL_FILES.md) da
issue #97. O recorte cobre apenas `m_FileID=0` com PathID não nulo.
O verificador reproduz o censo, confere o SHA-256 do datapack T001 e
consulta cada alvo apenas na tabela do próprio arquivo de origem.

As **10.953 referências locais** de sete arquivos apontam para
**1.236 sprites distintos por arquivo/PathID**, sem alvos ausentes
ou de outra classe. Desse total, `resources.assets` concentra
10.895 referências a 1.192 sprites. A consulta ao dump por arquivo
confirma os denominadores independentemente do verificador.

Este resultado, junto às evidências externas (45.708 referências),
cobre os 56.661 ponteiros não nulos do censo de 63.395 registros.
Os 6.734 restantes são nulos. A cobertura é do dump e alguns dos
recortes externos seguem em PR, não uma declaração de paridade.

O relatório compacto conserva as exceções, os totais por arquivo e o
SHA-256 das linhas detalhadas de cada arquivo. Use `--details` com
outro caminho de saída para gerar todas as linhas e inspecionar um PathID.
O agregado não afirma que cada sprite foi renderizado nem que as imagens
nulas sejam falhas. Não houve execução Unity/Android nem alteração de fila.

## Reproduzir

Com `tools/requirements-avatar.txt` instalado e o membro T001 extraído,
use um diretório temporário com pelo menos 330 MB disponíveis.

```sh
python tools/reconcile_image_local_targets.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_image_local_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_image*.py'
```
