# T017: amostra de objetos gráficos no datapack

Parte da #97. O inventário T017 do APK base não incluía o split de
recursos. Este recorte lê as tabelas de objetos de três arquivos do
datapack T001: dois níveis com contratos T042 existentes e um arquivo
de recursos separados, para contrastar os dois tipos de conteúdo.
Não é uma amostra representativa nem uma varredura integral.

| Arquivo UnityFS | Índice | Bytes | Objetos | Classes gráficas do recorte |
| --- | ---: | ---: | ---: | --- |
| `level239` | 699 | 39.688 | 293 | 0 |
| `sharedassets253.assets` | 732 | 258.488 | 375 | 23 Texture2D, 19 Sprite, 7 Material |
| `level253` | 734 | 166.136 | 1.311 | 0 |

Foram examinadas **3 de 737 entradas** (464.312 bytes selecionados).
Os hashes dos dois níveis coincidem com os contratos T042 versionados.
Os 49 objetos gráficos são declarações no arquivo de recursos, não prova
de que alguma cena os referencia. Não foram decodificados pixels,
resolvidos ponteiros, nem carregados sprites no motor. Zeros valem
apenas para a tabela e classes examinadas, inclusive SpriteAtlas.
A fila e as issues não mudaram; o inventário integral e a validação no
Unity/Android permanecem pendentes.

## Reproduzir

Com as dependências de `tools/requirements-avatar.txt` instaladas, forneça
o membro UnityFS extraído de um split já verificado contra o inventário
T013. O script verifica tamanho e SHA-256 do membro contra T013, depois
descompacta apenas os blocos que cruzam as três entradas selecionadas.

```sh
unzip -p /caminho/split_UnityDataAssetPack.apk assets/bin/Data/datapack.unity3d > /caminho/datapack.unity3d
python tools/reconcile_datapack_render_sample.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_datapack_render_sample.json --check
python -m unittest discover -s tools -p 'test_reconcile_datapack_render_sample.py'
```
