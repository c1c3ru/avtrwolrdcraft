# T019: tabelas de localização candidatas para AFC

Continua o [levantamento de chaves](T019_LOCALIZATION_KEY_REFS.md) da
issue #97. Em `resources.assets` do datapack T001 (SHA-256 verificado),
encontrei cinco TextAssets JSON nomeados por idioma: `en`, `es`,
`fr`, `id` e `pt`. Cada um contém 664 pares chave/valor sob uma raiz
com o próprio código do idioma.

Cada tabela contém **543 das 581 chaves AFC** inventariadas, todas com
valor não vazio. As mesmas 38 chaves ficaram fora das cinco tabelas.
O relatório registra PathID, hash, contagens e as chaves não encontradas;
não republica os textos.

O recorte leu 1.625 dos 1.626 TextAssets de `resources.assets`; um ficou
acima do limite de 16 MiB por objeto. O filtro identificou JSONs com
nome de idioma e dicionário de strings; não cobre outras entradas
UnityFS, formatos ou recursos baixados. A correspondência indica uma
fonte local para essas chaves, mas não demonstra qual tabela é usada
em execução, a qualidade da tradução, nem que as outras 38 estejam
ausentes do APK. Unity/Android não foram executados. A #97 segue aberta.

## Reproduzir na raiz

Com as dependências de `tools/requirements-avatar.txt` instaladas e o
membro UnityFS T001 obtido conforme T014:

```sh
python tools/unityfs_extract_entry.py resources.assets \
  --bundle /caminho/datapack.unity3d --output-dir /caminho/temporario
python tools/reconcile_afc_locale_tables.py --resources /caminho/temporario/resources.assets \
  --output reports/recon/t019_afc_locale_tables.json --check
python -m unittest discover -s tools -p 'test_reconcile_afc_locale_tables.py'
```
