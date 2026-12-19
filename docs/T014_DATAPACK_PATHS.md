# T014: diretório do datapack e referências externas do APK base

Parte da #97. O script verifica o APK do split e o membro
`assets/bin/Data/datapack.unity3d` contra o [T013 completo](T013_APK_MEMBER_INVENTORY.md).
A leitura cobre o diretório UnityFS, sem carregar as cenas ou descompactar o
conteúdo de cada entrada. A versão do motor declarada nesse pacote é 2022.3.70f1.

## Resultado

- **737 entradas distintas** e **24.840 blocos**, sem caminhos duplicados.
  Há 253 entradas cujos nomes seguem o padrão `level<N>`; isso não confirma
  o vínculo com nomes de cena ou o comportamento do jogo.
- **6 de 10 referências externas** sem correspondência no diretório do APK
  base têm um caminho exato e único neste pacote: `resources.assets` e
  `sharedassets{1,4,5,6,32}.assets`.
- As outras **4 ocorrências** são repetições de
  `Library/unity default resources`. O caminho não está no diretório do
  datapack. Isso não demonstra ausência dos recursos padrão do motor.

O cruzamento não normaliza nem aproxima nomes. O relatório preserva cada
ocorrência de origem e o índice dos possíveis alvos; não resolve ponteiros
para objetos e não representa aceite Unity/Android. A fila não foi alterada
e a #97 permanece aberta.

## Reproduzir

Com as dependências de `tools/requirements-avatar.txt` instaladas e espaço
temporário para o membro verificado (cerca de 1,34 GB):

```sh
python tools/reconcile_datapack_paths.py --apk /caminho/split_UnityDataAssetPack.apk \
  --output reports/recon/t014_datapack_paths.json --check
python -m unittest discover -s tools -p 'test_reconcile_datapack_paths.py'
```
