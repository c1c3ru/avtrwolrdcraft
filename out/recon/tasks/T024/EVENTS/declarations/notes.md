# T024/EVENTS/declarations — notas

- **Censo recontado:** 458 linhas em `t024-reconciliation/events.jsonl` (confere com o
  SHA `488d1b84…` citado na reconciliação). Metadados do censo copiados verbatim
  para `events_resolved.jsonl` (token, metadata_offset, declaring_type, accessors).
- **Método:** accessors `add_`/`remove_` resolvidos por `method_definition_index`
  em `metadata_methods.jsonl` (120.743 linhas, SHA `7d6a73ce…`); subscribers =
  métodos que fazem `BL` direto ao vaddr do `add_` (mapa `bl_map.jsonl` do passo
  compartilhado de desassembly, secoes `.text`+`il2cpp`, delta 0x4000 re-derivado);
  chamador atribuído por bisect sobre os vaddrs de início de método.
- **Resultados:** 449/458 `add_` resolvidos (9 com vaddr nulo), 449/458 `remove_`
  resolvidos (9 com vaddr nulo), 0 accessors ausentes do índice de métodos.
  359 eventos com ≥1 subscriber estático (1.281 arestas); 90 com `add_` resolvido
  e **nenhum** BL estático ao `add_`. 354 com ≥1 remover estático (1.306 arestas);
  95 sem.
- **Effects:** `unknown` nos 458. Evidência STATIC (`game_executed=false`); nenhum
  efeito de runtime é observável por este método.
- **Ordem de invocação:** não determinada (nenhum evento teve a lista de invocação
  reconstruída; Stage2 com 2 assinantes continua unknown — ver filho scene-subscribers).
- **Divergências / unknowns:**
  - Os 90 eventos sem subscriber estático ficam `unknown`, NÃO "sem subscribers":
    registro pode ocorrer por atribuição direta de campo `Action` (`Delegate.Combine`
    + `stfld`, sem chamada ao `add_`), por delegate indireto, por reflexão, ou o
    evento pode ser código morto. Distinguir é trabalho de Onda B (análise por item
    do corpo do `add_` e dos `stfld` no campo do evento). Exemplos: os 4 eventos de
    `ListPositionCtrl` (`OnInitAction`, `OnStopAction`, `OnBeginDragAction`,
    `OnInstanceInitAction`), `PazuCore.Window.OnWindowOpenEvent/Close/Destroy`.
  - Os 9 eventos com accessors de vaddr nulo (métodos sem corpo nativo no índice)
    não puderam ter subscribers levantados por BL; lista em `events_resolved.jsonl`
    (`resolution: unknown_null_vaddr`).
  - Bloco não-token de 6.390 entradas (`T024/non_token_block_6390`): possível causa
    de registros invisíveis, não provada por item.
  - Aceite do pai T024 depende de T022/T023 de fato (`T024/t022_inventory_incomplete`,
    `T024/t023_unreconciled`).
- **Veredito proposto:** `accept-partial` — inventário por item resolvido e
  subscribers estáticos levantados; effects e os 90 sem subscriber ficam unknown.
