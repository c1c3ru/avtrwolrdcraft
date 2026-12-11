# T015/SCENE: citação inverificável e reclassificação EventSystem/PersistentDataManager

## Achado sistêmico

239 das 254 subtarefas `T015/SCENE` já tinham sido revisadas independentemente
e rejeitadas. 191 delas (80%) compartilhavam o mesmo defeito estrutural:
citavam como evidência caminhos deliberadamente fora do controle de versão
(`out/navigation-map/*`, `assets/*` exceto `assets/exemplo_jogo_original/`,
`out/scene-extract/*` exceto os dois arquivos liberados), conforme o próprio
`.gitignore` (linhas 57-66: "Derived reconstruction evidence and queue
mutexes; keep source/manifests in Git." / "Extracoes brutas de cenas sao
regeneraveis e pesadas"). Um revisor limitado a um checkout git em um commit
fixo nunca pode buscar esses arquivos, mesmo quando a citação é legítima e
reproduzível por quem tem o APK fonte. Isso não é um erro de análise: é um
descasamento estrutural entre a classe de evidência citada e o que o
processo de revisão consegue verificar.

Análise por conjunto de códigos de defeito distintos por tarefa (não por
ocorrência bruta de texto, que é inflado pela frase "Conserto:" repetida uma
vez por defeito) mostrou que, das 191 tarefas:

- **128 (67%)** ficariam com zero defeitos restantes após duas camadas de
  correção mecânica e segura.
- **63 (33%)** têm também defeitos de conteúdo específicos por cena (contagens
  erradas de objetos nomeados, entradas faltantes em
  `out/recon/building_scenes.json`, agrupamento de múltiplas cenas, etc.) que
  exigem investigação própria por cena e não foram tocados nesta passada.

## As duas camadas corrigidas em lote

Implementadas em `tools/fix_t015_scene_citation_and_classification.py` e
aplicadas às 191 tarefas por `tools/batch_fix_t015_scene_run.py`:

1. **Disclosure de citação/proveniência.** Para cada citação que aponta a um
   caminho fora do git (segundo as mesmas regras do `.gitignore`), adiciona um
   par `<campo>_git_verifiable: false` + nota explicativa, sem alterar o
   conteúdo substantivo da análise. Hashes desatualizados de
   `tools/data/t015_type_category_rules.json` são reconferidos e corrigidos
   quando o arquivo está rastreado e atual mas o hash citado está obsoleto
   (24 tarefas eram desse subtipo, não citação ausente). `scene_authors` e
   `building_scenes_cross_check` são adicionados honestamente quando ausentes
   do esquema (apenas constatação factual, nunca presumindo
   escopo-esperado).

2. **Bug sistêmico EventSystem/PersistentDataManager.** Confirmado em ≥56
   notas de revisão independentes concordando no mesmo alvo: objetos com
   componente `EventSystem`/`StandaloneInputModule` ou
   `PersistentDataManager` classificados em `auxiliary_data` são
   reclassificados para `ui_infrastructure`, com os campos
   `classification_breakdown*` recalculados diretamente de `objects.jsonl`
   na mesma passada (nunca um número assumido).

## Fora de escopo nesta passada (documentado, não corrigido)

- Entradas faltantes em `out/recon/building_scenes.json` (exigiria adicionar
  dados reais de edifício/cena — decisão de conteúdo, não mecânica).
- Contagens erradas específicas por cena (ex.: objetos "Secret_01..08",
  "Huge_Decoration_Bubble_01..03").
- Agrupamento de múltiplas cenas e qualquer outro código de defeito de
  conteúdo único.

Tarefas cuja rejeição dependia só desses pontos permanecem rejeitadas após
esta passada. O script nunca marca como resolvida uma tarefa por defeitos que
não tocou — ver `reports/recon/t015_scene_batch_fix_2026-12.json` para o
relatório completo, por tarefa, das mudanças efetivamente aplicadas.

## Caso-piloto

A tarefa `T015/SCENE/253-3d21c69d2b05ed24` foi corrigida manualmente primeiro
(PR #172), como prova de conceito, antes de generalizar o padrão de correção
para o script de lote.
