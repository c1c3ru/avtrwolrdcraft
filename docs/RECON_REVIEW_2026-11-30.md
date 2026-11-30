# Revisao independente das 77 tarefas em `review` — 2026-11-30

Feita por um **agente de contexto novo** (nao e o autor das evidencias; nao viu os meus resumos), com a instrucao de tentar refutar e nao confirmar. E o mesmo modelo, entao e independencia de contexto,
**nao revisao humana**. Relatorio e vereditos integrais em `reports/recon/review_2026-11-30/{REPORT.md,verdicts.json}`.

## Resultado gravado na fila (`tools/recon_apply_review.py`, revisor `agente-revisor-independente`)
- **76 `accept` -> `done`**: as 74 classes `T020/CLASS` do build 1.230 e as 2 `Inventory*BuildData`.
- **1 `reject` -> `rejected`**: `T025/METHOD/5fe1bb4a25183678` (`HomePlayButton.LoadPlayScene`).
- Fila na revisao 540; `validate` OK; todas as referencias de evidencia de `done`/`rejected` com hash correto.

## O que o revisor reproduziu (T020)
- Hashes das 77 tarefas batem. Releitura no 1.230: as 74 classes decodificam, com instancias e `(path_id, arquivo)` identicos a cada `recount.json`.
- **Ablacao em todas as 74** (nao so uma amostra): sem o conserto do `List<String>` ficam ok 7; sem o do registro `[SerializeReference]` ficam ok 63; o `depends_on` de cada classe bate (63 so vector, 7 so registry, 4 os dois).
- A reconciliacao foi recomputada de `out/mb/_stats.json` e bate nas 74.
- **Achado novo**: reler as 74 no **build antigo** tambem decodifica tudo e a contagem bate exatamente com `ok + err + bad` antigo. Logo as **13 divergencias sao diferenca real entre builds, nao subcontagem antiga**
  (por exemplo `LevelItemConditionsResolver` 6 -> 24, `LevelStaticConditionsResolver` 2 -> 18, `SkeletonAnimation` 1.963 -> 2.005). Isso responde ao desconhecido que as evidencias deixaram em aberto.

## Por que a `HomePlayButton` foi rejeitada
O criterio diz que caminho indireto ou corpo relevante nao resolvido impede a completude semantica. O `blr x8` em `0x2058174` esta marcado como candidato estatico, `semantic_completion=false`, corpo so como janela, 6 incognitas e nenhum teste em dispositivo.
O que a evidencia afirma esta correto e honestamente rotulado; ela segue como parcial. **Posterior a esta revisao**: o despacho foi sustentado pelo offset `0x28` e pelos 149 deep links (`RECON_HOMEPLAY_DISPATCH_RESOLVED_2026-11-30.md`, PR #90).
O revisor nao viu isso (ficou como "nao verificado"); uma nova submissao pode usa-lo.

## Ressalvas do revisor que valem registrar
1. **`Inventory*BuildData`**: aceitas pela reproducao (decodificacao, ablacao e contagens no build antigo), mas a evidencia **nao declara o build** e as alegacoes semanticas ("224 pacotes", temas de loja) **nao foram verificadas**. No 1.230 os `path_id` de `InventorySkinsBuildData` sao outros (740343/740344).
2. `unknown_ids` esta vazio no `tasks.json` de todas, embora os `result.json` listem incognitas; nas 13 divergentes nao da para distinguir instancias que falhavam das extras.
3. `check_read=True` so prova que nao sobra nem falta byte; os 74 `result.json` dizem "Significado dos campos nao validado"; tipos referenciados lidos com a arvore do mesmo IL2CPP, sem referencia independente.
4. O revisor nao verificou o conteudo do mapa de 149 deep links, nem comportamento em dispositivo, nem cada chamada de `verified_calls`.
Confianca declarada pelo revisor: ~95% nos accepts (como evidencia de decodificacao e reconciliacao) e alta no reject.
