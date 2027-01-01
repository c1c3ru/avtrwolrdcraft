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
= clutter / contagem de filho visível != 1 = ambíguo / compartilhado com
um item fora do grupo de candidatos) pros **44 interiores**
de `out/recon/missing_items_cause.json`, não só a cabin. Resultado real
(`out/recon/missing_items_classification_all_interiors.json`):

- **676** itens ainda faltam no D4 inteiro (678 da linha de base, menos os 2
  já resolvidos pelo piloto, ambos da cabin).
- **427** têm renderer filho único e exclusivo **no recorte histórico**.
  São candidatos a investigação, não comprovação de drag nem de exclusividade
  em relação ao universo de objetos já funcionais.
- **63** itens em **19 grupos** de clutter de renderer compartilhado,
  espalhados por **5** dos 44 interiores — são grupos simples no recorte,
  mas a política da #217 precisa também distinguir compartilhamento complexo.
- **181** com contagem de filho visível diferente de 1 (a maioria: os 15
  `spine_only_not_marked` e o 1 `own_sprite_dropped_by_night_filter` da
  linha de base, que não têm `child_srs` visível nenhum — precisam de
  análise própria, fora do escopo deste classificador).
- **5** com um filho visível cujo índice também aparece em item com múltiplos
  filhos; não são exclusivos nem clutter simples.

### Correção de exclusividade (#199/#217, 28/12/2026)

A versão anterior (main `326528eb1015e698bdaa19f353e9a077c11c1205`)
agrupava índices somente entre itens não resolvidos com exatamente um filho
visível. Os cinco abaixo eram falsos exclusivos; o grupo agora considera os
filhos visíveis de **todos** os itens do relatório, inclusive resolvidos.

| Cena | goId candidato | client_index | goId não candidato |
|---|---:|---:|---:|
| school_t1s2 | 473 | 170 | 808 |
| school_t1s2 | 589 | 171 | 808 |
| school_t1s2 | 795 | 174 | 808 |
| supermarket_z1b4 | 564 | 162 | 1210 |
| supermarket_z1b4 | 569 | 161 | 1210 |

O campo aditivo `shared_with_non_candidate` contém a lista por item no
classificador de cabin e a contagem no resumo por interior/total; cada
entrada detalhada informa `other_go_ids`. Os itens não candidatos continuam
na sua categoria original (sem contagem duplicada). A soma passa de
432 + 63 + 181 para 427 + 63 + 181 + 5 = 676. As contagens da cabin e
os 19 grupos simples não mudaram. O relatório de causas permanece byte a
byte intacto; a classificação corrigida usa o mesmo snapshot, não uma
nova extração. Não escolhe política de pilha/representante e não muda
renderers em Unity. A política da #217 e o aceite em Unity/Android continuam
pendentes.

`interior_item_pilot.resolve()` só conhece "cabin" por design (`"não
adivinha se a extração mudar"`); pra qualquer outra chave devolve `{}` —
então hoje nenhum dos outros 43 interiores tem item resolvido pelo piloto,
só classificado. Estender o piloto pra eles é trabalho futuro, não decidido
aqui.

## Farmácia: falso positivo do filtro noturno (#199)

As duas vias históricas concordam para `pharmacy_t1s2` / `level26`:
`Night_Cream_L17` é o GameObject 520, LevelItem habilitado, com um
SpriteRenderer próprio 2135 habilitado, alfa 1 e hierarquia ativa.
O sprite 122036 consta como `resources_122036_Night_Cream_L17.png` na
via 1; a via 2 registra a causa estrutural `own_sprite_visible`.
A referência histórica anterior ao reparo está em
`out/recon/missing_items_cause.json` e
`out/recon/missing_items_cause_unitypy.json`.

O exportador `tools/export_world_map.py` descartava o renderer apenas pela
ocorrência de `night` no nome. A exceção se restringe à identidade completa
(cena, GameObject, renderer, nome, arquivo serializado, path ID do sprite e
nome do PNG), incluindo a origem `resources.assets` indicada pelo nome
gerado. Todos os demais filtros e variantes noturnas continuam inalterados.
Não generalizar a exceção se a extração de outra revisão mudar a identidade.

Cinco testes sintéticos executam o ponto de entrada real do exportador
com um leitor UnityPy substituído por objetos de teste: inclusão, alteração
de qualquer campo da identidade, variantes noturnas, renderer desativado ou
hierarquia inativa e renderer diurno. RED: 1/5 falhou no baseline; controle
adicional do ID do renderer também falhou antes do guard completo.
GREEN: 5/5 + 13 testes unitários históricos de classificação.

O arquivo de cena original, os PNGs, os relatórios D4 e a configuração
Unity **não foram regenerados**. A exceção não comprova drag, handler
contextual nem paridade; a classificação histórica continua preservada.
Para aceitar: reexportar level26 com os arquivos autorizados, confirmar
renderer 2135 e a nova lista do cliente, reavaliar D4 e validar no aparelho.

## D4: impedir verde por renderer compartilhado (#199/#217, 30/12/2026)

O comparador de L1 em `tools/parity_scenarios.py` mapeava cada índice de
renderer para um único `id` original. Se dois IDs distintos fossem
resolvidos para o mesmo índice, o último sobrescrevia o primeiro: a
presença do índice no cliente podia dar verde indevido e sua ausência
listava só um dos IDs.

Agora o comparador agrupa os IDs por índice e emite o campo aditivo
`shared_renderer_groups` (índice e IDs ordenados). D4 fica vermelho
enquanto houver compartilhamento entre IDs distintos, mesmo que
`missing` e `extra` estejam vazios. A presença do renderer não prova
ausência individual nem identidade independente; a ausência dele
lista todos os IDs atingidos em `missing`. Entradas `unknown` continuam
fora da comparação. O checkpoint grava os grupos na nota da dimensão;
`--no-write` não altera o checkpoint.

No snapshot base `731805ade59b6a2eb3315d582826a418ce168e44`, os 58
contratos e 58 manifestos de itens (2.837 entradas testáveis) ainda
não têm IDs distintos resolvidos para o mesmo índice: os resultados
existentes permanecem 44 vermelhos, 9 desconhecidos e 5 verdes em L1,
sem alterar listas de ausentes/extras. Os grupos históricos não
resolvidos da #217 continuam pendentes. A regra protege futuras
promoções e não seleciona política de representante/pilha ou altera
o código do jogo.

TDD em contrato sintético: baseline 12/12; novos quatro testes deram
3 falhas e 1 erro de campo ausente, depois 16/16. Suíte de paridade
33/33 e contrato 13/13; o workflow de classificação executa também
as 29 verificações focadas de L1/esquema. Nenhum relatório histórico
ou incidente de Unity/Android foi alterado; verde L1 não significa
que o item responde a gestos no aparelho.

### Auditoria de divergências D4 alinhada ao comparador (01/01/2027)

O PR #330 corrigiu o produtor de D4, mas a função
`contract_missing_ids` de `tools/check_d4_missing_consistency.py`
ainda copiava a lógica antiga (um ID por índice).
Em um contrato sintético com IDs 12 e 13 ligados ao mesmo renderer 5
ausente do manifesto, o comparador listava ambos; a auditoria perdia o
ID 12 e acusava uma divergência inexistente. Também podia deixar de
detectar uma nota D4 que omitisse esse ID.

A auditoria agora reutiliza `grade_items` e compara somente o conjunto
`missing`, preservando todos os IDs afetados. Renderer compartilhado
presente continua sendo motivo distinto de D4 vermelho, não uma
ausência individual. O filtro `unknown` e o recorte de cenários
vermelhos com ambos os arquivos disponíveis não mudaram.

RED: 2 falhas em 11 testes; GREEN: 11/11, incluindo o contrato sintético,
a nota produzida pelo comparador e a nota incompleta. As 54 verificações
de classificação, paridade, esquema e auditoria passaram. O workflow
de classificação passa a executar também as 11 verificações da auditoria.

Leitura sem gravação do snapshot
`21ded50d73490158ae1442e6ac7703b703f5fab1`: 44/44 cenários D4
vermelhos com contrato e manifesto, zero divergências de IDs ausentes.
Nenhum relatório histórico, contrato, manifesto, checkpoint ou código
Unity foi modificado. A correção é da auditoria (L1); não resolve os
itens faltantes, a política #217 nem o aceite por gesto no aparelho.
