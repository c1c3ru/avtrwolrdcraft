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

## O que segue aberto na #187

- Decidir o tratamento dos 10 registros sem evidências (acima).
- Decidir se `owner` deve continuar `null` nos 376 registros ou receber o
  identificador do lote, com nota de procedência. Esta etapa não decide isso.
- As 20 classes T020 em `blocked_external`, os 97 filhos T026 pendentes e o
  HomePlay continuam como estavam.
