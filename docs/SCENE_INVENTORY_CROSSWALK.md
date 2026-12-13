# #106: cruzamento dos inventários de cenas

## Escopo e critérios estáticos

Gerar uma linha por índice original de BuildSettings (T042), associar a
evidência T015 pelo índice declarado e cruzar os contratos do cliente com o
catálogo. Cada LevelType priorizado no PR #211 precisa aparecer, com todos
os candidatos por nome ou com a ausência explicitada.

- Para um contrato do cliente, o índice de build vem do `source_level` e da
  anotação no catálogo. O ID LevelType vem da chave do catálogo. Exemplo:
  cabana = LevelType 7, build 15. Não usar igualdade entre os números.
- Para um LevelType **sem contrato**, comparar o nome exato com o nome do
  arquivo de BuildSettings, retirando apenas o prefixo `Level_`. Aceitar
  como candidato único apenas um nome que aponte para um build não
  contratado. Reter colisões e ausências sem adivinhar aliases.
- A taxonomia de caminho, presença de payload, status de vínculo T015 e
  prioridade de avatar são evidências independentes. Nenhuma prova que a
  cena abre, que é jogável ou que os seus arquivos externos estão disponíveis.

## Resultado da revisão

O [inventário versionado](../reports/parity/scene-inventory-crosswalk.json)
contém **254 índices**, dos quais **58 com contrato e 196 sem contrato**.
Entre os **171 LevelType priorizados**, **164** têm candidato único por
nome entre os 196 índices, e **7** não têm nome exato em BuildSettings.
Dos **32 índices sem contrato e sem esse vínculo**, todos têm categorias
auxiliares pelo caminho (onboarding, editor, loja, mapas ou outros fluxos).
Os **seis prédios sem cena declarada** no mapa continuam em lista separada,
sem receber um índice por aproximação.

Os 254 índices T015 e T042 coincidem. T015 declara caminho em 188 e todos
esses 188 concordam com T042; 66 não declaram caminho nos campos aceitos.
O índice 0 (PreStart) consta em BuildSettings, mas não tem o payload local
candidato no relatório T042. Isso não o transforma em prédio ou conteúdo
baixável. Não foram reextraídos binários ou executados Unity/Android.

**Próximo lote sugerido:** `Hospital_F2_L158` (LevelType 148, candidato
build 140, 13 avatares). Já existe o hospital no catálogo (LevelType 147,
build 139). Antes de exportar, comprovar a transição F1→F2 e o retorno por
fonte independente. O nome correspondente, por si só, não comprova a rota.

**Reflexion:** subtrair 171 de 196 escondia os sete nomes sem correspondência.
O cruzamento por identidade deixa visíveis as duas lacunas (32 índices e
sete nomes), sem confundir classificação estática com paridade de jogo.

## Reproduzir

```sh
python tools/reconcile_scene_inventory.py --check
PYTHONPATH=tools python -m unittest test_reconcile_scene_inventory test_classify_uncovered_scenes test_classify_uncovered_scene_avatars test_prioritize_uncovered_scenes
```

Remover `--check` regenera o inventário. Na entrega, 34 testes passaram.
