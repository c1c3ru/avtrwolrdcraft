# T014: referências externas declaradas no UnityFS do APK base

Parte de #97. A entrada é o mesmo `assets/bin/Data/data.unity3d` da baseline
T001 (Avatar World 1.227/228), verificado pelos hashes T013 do APK e do membro.
O programa confere o diretório gerado contra T014 antes de abrir as tabelas
serializadas com a versão de UnityPy fixada em `tools/requirements-avatar.txt`.

## Resultado observado

- **5/5** entradas do diretório são arquivos serializados Unity v22.
- **15** registros nas tabelas externas: 9 de `globalgamemanagers`, 2 de
  `globalgamemanagers.assets`, 2 de `sharedassets0.assets`, 2 de `level0` e
  nenhum de `Resources/unity_builtin_extra`.
- **5** registros têm caminho literalmente idêntico a uma entrada do mesmo
  contêiner; **10** não (7 caminhos distintos). O denominador conta ocorrências,
  incluindo referências repetidas em arquivos diferentes, e não ativos únicos.

O JSON guarda o índice do diretório, o identificador local de arquivo externo
(iniciado em 1), caminho, GUID, tipo e eventual índice de destino. A coincidência
de caminho não prova que um objeto aponta para o destino ou que o Unity o
resolve no jogo. Os 10 registros sem coincidência não são declarados ausentes
do APK completo, do split, de recursos embutidos do motor ou do servidor.
O split de dados segue fora deste recorte. Não há grafo por objeto, cena ou
prefab, nem aceite em Unity/Android; #97 continua aberta.

## Como reproduzir

Na raiz do repositório, com UnityPy instalado conforme
`tools/requirements-avatar.txt`:

```sh
python tools/reconcile_unityfs_externals.py --apk /caminho/base.apk \
  --output reports/recon/t014_base_unityfs_externals.json --check
python -m unittest discover -s tools -p 'test_reconcile*.py'
```
