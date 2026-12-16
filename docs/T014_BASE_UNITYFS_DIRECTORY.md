# T014: diretório UnityFS do APK base 1.227 (228)

Recorte da #97 / #95 sobre o APK identificado em T001 e T013.
O [relatório](../reports/recon/t014_base_unityfs.json) amarra o SHA-256
do APK, o do relatório T013 e o do membro ZIP `assets/bin/Data/data.unity3d`.
O diretório UnityFS v8 contém cinco entradas e 516 blocos LZ4HC.
Offsets das entradas são relativos ao fluxo descomprimido; o início dos
blocos é relativo ao membro ZIP. Nomes repetidos seriam preservados por
ordem de entrada e sinalizados; não apareceram no exemplar medido.

A ferramenta reutiliza o leitor de diretório do extrator existente,
copia apenas o membro verificado para um arquivo temporário e não
descomprime os blocos de conteúdo. O `--list` do extrator legado
confirmou os cinco nomes, tamanhos, offsets e o total de blocos.

## Reproduzir

Com as dependências de `tools/requirements-avatar.txt` instaladas:

```sh
python tools/reconcile_unityfs_directory.py --apk apk/base.apk \
  --output reports/recon/t014_base_unityfs.json --check
python -m unittest discover -s tools -p 'test_reconcile*py'
```

Ficam pendentes o conteúdo do split com ponteiro LFS, o grafo de
referências externas, a versão do aparelho e a execução Unity/Android.
O diretório não prova que uma cena carrega, nem muda os estados da fila.
