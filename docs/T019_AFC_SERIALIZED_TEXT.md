# T019: origem serializada das chaves fora das tabelas AFC

Complementa o [inventário das cinco tabelas](T019_AFC_LOCALE_TABLES.md).
O resultado do #261 foi reproduzido com o `resources.assets` T001
verificado. As mesmas 38 chaves que não aparecem nessas tabelas
correspondem a **173 instâncias AFC**, todas em `resources.assets`.

Em cada instância, a chave AFC e um texto não vazio estão no mesmo
GameObject: 166 componentes `UnityEngine.UI.Text` e 7
`TMPro.TextMeshProUGUI`. O cruzamento dos dumps usa o par
(arquivo, PathID local do GameObject). A conferência nos bytes
originais verifica o ponteiro de proprietário e a presença da
chave e do texto com seus prefixos de comprimento nos respectivos
objetos serializados. O relatório conserva contagens e um exemplo
de PathIDs por chave sem republicar frases do jogo.

Há portanto texto armazenado localmente para todas as 38 chaves
nesse conjunto. Pelos nomes, incluem menu principal, controle parental,
compras e avisos. Isso não prova que o jogo escolhe esse texto como
fallback, que existe tradução separada para cada idioma, ou que não
há substituição remota. Ainda falta validar o comportamento no
Unity/Android. A #97 e a fila não foram alteradas.

## Reproduzir

Use o arquivo `resources.assets` obtido como no relatório do #261.

```sh
python tools/reconcile_afc_locale_tables.py --resources /caminho/resources.assets \
  --output reports/recon/t019_afc_locale_tables.json --check
python tools/reconcile_afc_serialized_text.py --resources /caminho/resources.assets \
  --output reports/recon/t019_afc_serialized_text.json --check
python -m unittest discover -s tools -p 'test_reconcile_afc*.py'
```
