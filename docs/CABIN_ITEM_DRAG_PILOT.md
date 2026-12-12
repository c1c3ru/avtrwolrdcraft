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
