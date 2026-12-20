# T019: comparação das tabelas AFC em português e inglês

Parte da #97. Usa as entradas `pt` e `en` identificadas no
[inventário AFC](T019_AFC_LOCALE_TABLES.md). O verificador confirma
os hashes do arquivo e das duas tabelas antes de comparar somente
as chaves AFC conhecidas. O rótulo no pacote é `pt`, sem variante regional.

- **543 pares não vazios**: 470 têm texto diferente e 73 são exatamente
  iguais. A igualdade é uma lista para revisão, não uma falha automática:
  nomes, números e outros rótulos podem ser iguais de propósito.
- Quatro pares contêm marcação rich text; as duas tabelas mantêm a
  mesma sequência de tags e atributos reconhecidos.
- Nenhum par contém marcadores dos formatos de chaves `{0}`, `{name}`
  ou printf que o script procura. Isso não cobre formatos dinâmicos
  desconhecidos ou substituição de texto em execução.
- As 38 chaves fora das duas tabelas ficam fora do denominador.
  O [rastreio separado](T019_AFC_SERIALIZED_TEXT.md) registra o texto
  local de origem, sem afirmar que ele possui tradução por idioma.

O relatório inclui os IDs para revisão, sem republicar valores.
Não avalia qualidade da tradução, apresentação ou a seleção de idioma
em Unity/Android; a #97 continua aberta.

## Reproduzir

Com `tools/requirements-avatar.txt` instalado e `resources.assets`
extraído do datapack T001:

```sh
python tools/reconcile_afc_pt_comparison.py --resources /caminho/resources.assets \
  --output reports/recon/t019_afc_pt_comparison.json --check
python -m unittest discover -s tools -p 'test_reconcile_afc*.py'
```
