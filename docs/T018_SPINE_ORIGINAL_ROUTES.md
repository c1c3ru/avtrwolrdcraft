# T018: rotas históricas completas até Texture2D (#97/#203)

Complementa [dimensões e candidatos](T018_SPINE_PNG_BINDINGS.md).
Base: `0c2ef52e32cd23ae8c33629f76da72b2f46322df`.

O recorte anterior produziu apenas candidatos por nome/arquivo.
Agora o auditor lê os quatro dumps versionados
`out/mb/Spine.Unity.{SkeletonDataAsset,SpineAtlasAsset,SkeletonAnimation,SkeletonGraphic}.jsonl.gz`
e o inventário histórico `out/recon/tasks/T032/spine-links.json`.
Reproduz a regra de nomenclatura do exportador `export_spine_original.py`
(com ordenação de variantes pelo contador de uso, arquivo e PathID),
confere o arquivo de origem e o contador com o índice do cliente,
segue os PPtrs de SkeletonDataAsset aos SpineAtlasAssets, materiais
e `mainTex`, inclusive os fileIDs externos. O nome de página deve
coincidir exatamente. Qualquer elo desconhecido impede a classificação
única; identidades repetidas de uma mesma textura são deduplicadas
por (arquivo, PathID), nunca só por nome.

| Grupo | Páginas | Rota única completa no dump | Texturas distintas |
|---|---:|---:|---:|
| Divergências dimensionais não pertencentes ao blob transparente | 181 | 181 | 178 |
| Páginas transparentes sem candidato no próprio catálogo especializado | 298 | 298 | 298 |

Os dois casos antes ambíguos de dimensão e os 197 casos antes
ambíguos de páginas transparentes foram resolvidos ao restringir
a busca à cadeia exata do skeleton/atlas. Todos os 479 alvos também
pertencem às listas de candidatos calculadas no recorte anterior.
O relatório registra por página o arquivo e PathID de skeleton,
atlas, material e textura, bem como hashes dos insumos.

Isto demonstra uma cadeia **nos dumps históricos versionados**, não
conversão correta, dimensões reais no APK T001, que a textura existe
na build atual ou que é carregada em uma skin específica. Próximo
passo: ler cabeçalho do Texture2D original dos 178+298 alvos distintos
(sem contar sobreposição entre grupos) na baseline verificada, comparar
dimensões e proveniência; tratar separadamente o contexto runtime.
Não alterar o jogo, fila ou status de aceite. #97 e #203 continuam abertas.

## Reprodução

```sh
python tools/reconcile_spine_original_routes.py --ref 0c2ef52e32cd23ae8c33629f76da72b2f46322df --previous reports/recon/t018_spine_png_bindings.json --output reports/recon/t018_spine_original_routes.json --check
python -m unittest discover -s tools -p 'test_reconcile_spine*.py'
```
