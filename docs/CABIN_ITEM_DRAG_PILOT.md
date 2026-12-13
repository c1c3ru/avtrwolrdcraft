# Piloto: arrastar dois itens na cabana (#104)

**Escopo SDD:** tratar dois `LevelItem` cuja aparência já existe no cliente como
sprite filho visível e único. Usar o mesmo drag de mundo já empregado pelos
itens existentes. Não acrescentar regras de transformação, encaixe, ownership,
persistência, colisão ou inventário.

| LevelItem em level15 | Sprite filho | Índice no cenário atual |
|---|---|---:|
| 914 · Food_Spaghetti_Box | resources_126519_Food_Spaghetti_Box | 250 |
| 979 · Food_Snackbar_01_Box | resources_180559_Food_Snackbar_01_Box | 247 |

Os relatórios versionados `out/recon/missing_items_cause.json` e
`missing_items_cause_unitypy.json` são a linha de base histórica da #104.
Ambos registram o sprite filho e o LevelItem habilitado; cada caixa tem só
um sprite visível presente no cliente e nenhum filho de estado alternativo
registrado na via 1. O índice é recomputado pelo nome do renderer, sprite
e posição, e não persistido na regra. A exportação falha se a identidade
ficar ausente, ambígua, invisível ou já estiver ocupada.

**Critério estático:** o comparador D4 passa de 90/134 a 92/134, sem extras;
42 itens continuam faltando na cabana. D4 permanece vermelho. A textura
versionada de cada caixa existe. Nenhum outro interior muda.

```sh
python -m unittest discover -s tools -p test_interior_item_pilot.py
python tools/parity_scenarios.py cabin --no-write
```

**Aceite de runtime (pendente):** abrir cabin em Unity/Android, arrastar cada
caixa, conferir que só o sprite correto se move e que, ao soltar, volta à
ordem de desenho original. Verificar também item preexistente, toque ao lado
e arrasto de câmera. Não marcar a transformação das caixas como validada.

**Reflexion:** a evidência por item é mais útil que a semelhança do nome.
Vários talheres compartilham o mesmo índice no relatório histórico, e
mochilas podem usar vários sprites; promover todos os descendentes como
itens independentes confundiria identidade e comportamento. Os 42 restantes
precisam de política explícita para as ambiguidades, grupos de sprites e
handlers; isso não faz parte deste piloto.

## O D4 inteiro, não só a cabin (#199)

`tools/classify_cabin_missing_items.py` (acima) generalizou pra
`tools/classify_missing_items_across_interiors.py`, rodando a mesma
classificação (renderer único e exclusivo / grupo de renderer compartilhado
= clutter / contagem de filho visível != 1 = ambíguo) pros **44 interiores**
de `out/recon/missing_items_cause.json`, não só a cabin. Resultado real
(`out/recon/missing_items_classification_all_interiors.json`):

- **676** itens ainda faltam no D4 inteiro (678 da linha de base, menos os 2
  já resolvidos pelo piloto, ambos da cabin).
- **432** têm renderer único e exclusivo — mesma prova dos 2 já pilotados,
  candidatos diretos a uma futura extensão do piloto por interior.
- **63** itens em **19 grupos** de clutter de renderer compartilhado,
  espalhados por só **5** dos 44 interiores — a decisão de política pedida
  na #217 cobre esses 5, não todos os 44.
- **181** com contagem de filho visível diferente de 1 (a maioria: os 15
  `spine_only_not_marked` e o 1 `own_sprite_dropped_by_night_filter` da
  linha de base, que não têm `child_srs` visível nenhum — precisam de
  análise própria, fora do escopo deste classificador).

`interior_item_pilot.resolve()` só conhece "cabin" por design (`"não
adivinha se a extração mudar"`); pra qualquer outra chave devolve `{}` —
então hoje nenhum dos outros 43 interiores tem item resolvido pelo piloto,
só classificado. Estender o piloto pra eles é trabalho futuro, não decidido
aqui.
