# T019: referências de localização nos componentes da interface

Complementa o [índice T019](T019_DATA_INVENTORY.md) da #97. Cruza chaves
serializadas em três dumps de componentes com as 48 chaves da tabela
inglesa `core_text_en.json`. Usa comparação exata, sensível a
maiúsculas e sem ajustar espaços, e registra o SHA-256 de cada fonte.
Não exporta valores traduzidos.

| Componente | Registros | Em branco | Chaves distintas não vazias | Correspondências exatas |
| --- | ---: | ---: | ---: | ---: |
| LocalizedText do framework | 3 | 1 | 2 | 2 |
| AFC LocalizedText | 593 | 0 | 46 | 0 |
| AFC LocalizedTextMeshPro | 3.400 | 391 | 535 | 0 |

As duas chaves observadas do framework, `soon` e `select_language`,
constam na tabela inglesa. A união dos dois dumps AFC contém **581
chaves distintas**, nenhuma naquela tabela. Portanto, o corpus inglês
do framework não serve de denominador para a cobertura dos textos AFC.
Para medir traduções AFC, primeiro é preciso localizar e identificar
seu corpus de valores, sem presumir que é remoto nem que está ausente
do APK. Campos em branco não são automaticamente falhas de tradução.

A verificação não atribui versão de APK aos dumps nem confirma o valor
carregado ou a exibição em Unity/Android. A issue #97 permanece aberta.

## Reproduzir

```sh
python tools/reconcile_localization_key_refs.py --output reports/recon/t019_localization_key_refs.json --check
python -m unittest discover -s tools -p 'test_reconcile_localization_key_refs.py'
```
