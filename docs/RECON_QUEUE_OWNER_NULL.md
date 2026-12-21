# Registros `done` sem responsável na fila (#187)

Relatório: `reports/recon/queue_owner_null_reconciliation.json`.
Ferramenta: `tools/reconcile_queue_owner_null.py` (somente leitura; `--check`
falha se o relatório versionado estiver desatualizado). Testes:
`tools/test_reconcile_queue_owner_null.py`.

A ferramenta **não escreve na fila e não preenche `owner`**. Ela cruza, para
cada registro `done` com `owner: null`, as tentativas da fila, o `claim.json`
citado nas evidências e o parecer, e lista as divergências. Atribuir autoria
continua sendo decisão humana.

## Resultado na revisão 2395 da fila

| Pai | `done` sem `owner` | `claim.json` nas evidências |
|---|---:|---|
| T026 | 352 | 352 (todos) |
| T021 | 14 | nenhum |
| T024 | 7 | nenhum (e sem evidências, ver abaixo) |
| T023 | 3 | nenhum (e sem evidências, ver abaixo) |
| **Total** | **376** | |

A #187 falava em 173 registros T026 na revisão 2087. Os lotes 2 a 4 e 20 a 24,
fechados depois, levaram o número a 352. O validador deixou de exigir `owner`
em `done` (decisão D-R1 em `tools/recon_queue.py`), então esses registros não
travam mais a fila por si.

### T026: duas fontes de autoria, nenhuma contradição

- Em todas as 366 entradas com evidências, cada arquivo existe e tem o
  SHA-256 registrado.
- Em 350 dos 352 registros T026 o `claim.json` cita a própria tarefa e traz um
  `worker` diferente do `owner` da tentativa. A tentativa guarda o lote
  (`batch1-t026`, `batch4-t026`, `batch20-24-t026`, `batch2-t026`,
  `batch3-t026`, `pilot-t026-batch-0`). O `claim.json` guarda o sub-lote ou
  filho (161 nomes distintos, por exemplo `batch-01-sub-batch-1` ou
  `batch-20-child-1-of-5`). Os nomes são compatíveis, mas são identificadores
  de etapas diferentes, e nenhum dos dois é o responsável pela tarefa no
  sentido do `claim()` da fila. Por isso nada foi preenchido.
- 2 registros (`020017ff` e `0200181c`) têm `claim.json` sem campo `worker`.
  O campo `owner` desses arquivos é a classe C# dona da máquina de estados,
  não um autor.
- Em nenhum dos 376 o revisor coincide com o autor da tentativa ou com o
  `worker` do claim. A propriedade que o validador ainda exige (revisão
  independente) se mantém.

### T021, T023 e T024

Os 24 registros têm só o `owner` das tentativas (`onda-a-t021`,
`onda-b-t021`, `onda-a-t023`, `onda-a-t024`, `onda-b-t024`) e nenhum
`claim.json`. Não há segunda fonte para cruzar.

## Bloqueio novo: 10 registros `done` sem evidências

`python3 tools/recon_queue.py status` (e todo comando que carrega a fila)
falha hoje na `main` com
`T023/FIELD_OFFSETS/dictionary: submitted/completed tasks require evidence`.
`verify` acusa o mesmo em T023 e T024. A causa são 10 registros aceitos nas
Ondas A e B de T023 e T024 (PRs #267, #269 e #273) gravados com
`evidence_refs: []`:

- T023: `FIELD_OFFSETS/dictionary`, `TYPES/value-reference`,
  `STRINGS/layout`.
- T024: `VTABLE/census`, `GENERICS/instantiation-identity`,
  `GENERICS/invokers-rgctx`, `DELEGATES/indirect-call-census`,
  `EVENTS/scene-subscribers`, `EVENTS/declarations`,
  `REFLECTION/call-sites`.

O relatório lista, para cada um, os arquivos da pasta da tarefa com o hash
atual e se esse hash aparece citado em algum `review*.json` da mesma pasta.
Em nenhum dos 10 o hash atual do `result.json` é citado pelos pareceres, e o
parecer gravado na fila não tem `evidence_refs`. Ou seja, não há prova de que
o arquivo de hoje é o que foi revisado. Além disso,
`T023/FIELD_OFFSETS/dictionary` declara `field_offsets.jsonl` como saída e o
arquivo não está no repositório.

Preencher `evidence_refs` com os hashes atuais destravaria a ferramenta, mas
certificaria arquivos que ninguém revisou com esse hash. Fica para decisão:
uma nova revisão independente que cite os hashes, ou o rebaixamento dos 10
registros para `review` até lá.

## Re-revisão dos 10 registros (escolha do usuário: nova revisão com os hashes)

Ferramenta: `tools/review_t023_t024_evidence_187.py` (precisa do
`libil2cpp.so` com SHA-256 `b63661fa…`). Ela grava
`out/recon/tasks/<id>/hash-review-187.json` com o veredito, as checagens e o
SHA-256 de cada arquivo usado. Não altera a fila.

Aceitos (6). Os arquivos estão versionados e as checagens passam:

- `T023/TYPES/value-reference`: recontagem própria das declarações no
  DiffableCs dá class 12.642, struct 2.152, enum 1.414, interface 651
  (16.859), igual ao registro. A lista por tipo não está versionada, mas é
  re-derivável pela regra declarada.
- `T023/STRINGS/layout`: `String.cs:23-24` e as quatro instruções citadas
  (`get_Length`, `get_Chars` ×2, `IsNullOrEmpty`) lidas nos bytes conferem.
- `T024/DELEGATES/indirect-call-census`: varredura própria do padrão
  ldr/ldr/ldr/blr acha exatamente os mesmos 467 sítios; o disassembly de
  cada linha confere.
- `T024/EVENTS/scene-subscribers`: cada desvio registrado aponta para o
  add/remove do evento indicado, nos bytes.
- `T024/EVENTS/declarations`: 458 eventos com os mesmos tokens do
  inventário; os 898 acessores resolvidos conferem em nome, token e início
  de método.
- `T024/REFLECTION/call-sites`: os 11.078 sítios são B/BL para a API
  registrada, e uma varredura própria acha os mesmos sítios. Ressalva: o
  `result.json` afirma 1 alvo resolvido e 139 parciais, mas as linhas
  versionadas trazem todos como unknown. Só o censo fica certificado.

Não aceitos (4). Um entregável que a acceptance exige não está no
repositório, então não há hash para citar:

- `T023/FIELD_OFFSETS/dictionary`: falta `field_offsets.jsonl` (a acceptance
  pede o JSONL versionado). Recontagem própria: 72.683 declarações com
  `//Field offset:` fora do `<PrivateImplementationDetails>` (mais 395
  ali), contra 72.682 no registro; a diferença de 1 não foi localizada.
- `T024/VTABLE/census`: faltam `vtable_census.jsonl` e `vtable_slots.jsonl`.
- `T024/GENERICS/instantiation-identity`: faltam
  `generic_method_functions.jsonl` e `method_specs_identity.jsonl`.
- `T024/GENERICS/invokers-rgctx`: falta `invoker_map.jsonl`.

## Aplicado na fila (revisão 2395 → 2405)

Decisão do usuário: voltar os 4 não aceitos para `pending`. A gravação foi
feita por `tools/apply_hash_review_187.py`, que lê os fragmentos crus (o
`load_shard` recusava T023 e T024), aplica a mudança, roda a validação
completa da fila e grava por `write_shard`/`write_index`, com uma revisão e
uma entrada de histórico por registro. Rodar de novo é recusado.

- Os 6 aceitos têm `evidence_refs` com os hashes citados (incluindo o
  próprio `hash-review-187.json`) e o parecer novo; o parecer anterior fica
  citado na nota e nos arquivos `review*.json` da pasta.
- Os 4 não aceitos estão `pending`, sem parecer, com o motivo em
  `next_action` e na última tentativa (`reopened_at`, `reopen_note`).
- `recon_queue.py verify` volta a dar zero divergências e `status` carrega:
  done 743, pending 175, ready 11, blocked_external 20, rejected 1.

`T023/STRINGS/layout` continua `done` e depende de
`T023/FIELD_OFFSETS/dictionary`, que agora está `pending`. O contrato de
String foi conferido sem o dicionário, mas a ferramenta da fila não
aceitaria esse parecer hoje por causa da dependência aberta.

## O que segue aberto na #187

- Decidir se `T023/STRINGS/layout` fica `done` com a dependência aberta.
- Refazer os 4 registros reabertos, com os entregáveis versionados.
- Decidir se `owner` deve continuar `null` nos 372 registros ou receber o
  identificador do lote, com nota de procedência. Esta etapa não decide isso.
- As 20 classes T020 em `blocked_external`, os 97 filhos T026 pendentes e o
  HomePlay continuam como estavam.
