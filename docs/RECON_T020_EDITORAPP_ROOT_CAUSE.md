# T020: causa-raiz das 20 classes `PWC.EditorApp.*` bloqueadas (#187)

Relatório: `reports/recon/t020_editorapp_root_cause.json`.
Ferramenta: `tools/reconcile_t020_editorapp.py` (somente leitura; `--check`
falha se o relatório estiver desatualizado). Testes:
`tools/test_reconcile_t020_editorapp.py`.

## Resultado

As 20 tarefas `T020/CLASS/*` em `blocked_external` têm a mesma causa, agora
conferida classe a classe:

- **Par binário/metadata certo.** `libil2cpp.so` e `global-metadata.dat` têm
  os SHA-256 do par revisado em `T021/PAIR/b63661fa60c2-1ea14cf5829d`.
- **O tipo não existe no jogo publicado.** Nenhum dos 20 nomes, nem
  `EditorApp`, aparece no `global-metadata.dat`, no `libil2cpp.so` ou em
  qualquer arquivo do `out/cpp2il/DiffableCs`. Sem o tipo não há layout de
  campos para decodificar.
- **Os 24 objetos estão localizados** em
  `out/recon/editorapp/structural_decode.json` (19 em `resources.assets`, 3
  na cena `level252`, 2 em `sharedassets252.assets`). Para cada classe, o
  número de objetos é igual ao `err` da tarefa (soma 24).
- **O erro original se explica sem bug de parser.** Em todas as 20, "Expected
  to read N bytes" é o tamanho do objeto, e "only read M bytes" é exatamente
  o cabeçalho de `MonoBehaviour` desse objeto (`m_GameObject` 12 +
  `m_Enabled` 4 + `m_Script` 12 + `m_Name` 4 + nome alinhado a 4). O parser
  leu só os campos da base porque o tipo removido não tem campos a somar.
  Exemplo: `EAEditorAssetsIndexer` tem `m_Name`
  `PTLSimpleBackground_LevelMaker` (30 bytes), então o cabeçalho tem 64
  bytes, como no erro.

Os 106 registros `done` de T020 não foram tocados.

## Limites

- Os tamanhos e nomes dos objetos vêm de `structural_decode.json`, gerado por
  `tools/resolve_editorapp_context.py` em 2026-11-25. Esta etapa não
  reextraiu os objetos dos bundles (exige o datapack e memória).
- Nomes e tipos dos campos dessas classes continuam desconhecidos.

## Situação na fila

A acceptance das 20 tarefas pede "demonstrar a decodificação/layout
corrigidos". Isso não é possível: não há layout no jogo publicado. A nota das
tarefas ainda diz que a identificação dos objetos está "bloqueada por RAM",
o que deixou de ser verdade em 2026-11-25. A fila não foi alterada; o
tratamento (manter bloqueadas com a nota atualizada, ou encerrar) fica para
decisão.
