# Revisão independente 1 — T026 lote 27, grupos A+B

Revisor 1 (não preparou o lote). Método: re-medição mecânica a partir dos arquivos em disco,
script `review/_mech_check.py` (resultados em `review/_mech_results.json`), mesmo método dos
lotes 20–26 + gates do lote 27 (`blocking_unknowns[]`, regra scheduler-como-bloqueador,
unicidade semântica dos U<n>, `file_offset`/strict-taken ausentes, citações verbatim,
divergências de linhas). Nenhuma escrita no GitHub, nenhum clone, nenhum código do repo executado.

Base: main `357deda8`, índice rev 2405 (743/11/175/20/1, total 950), fragmento T026 rev 2339
(SHA `5b01cfee…`, 353/0/97/0/0/450). Seleção conferida: os 10 filhos são exatamente os
pending-sem-attempts [0:10] da fila viva, e os 20 da seleção são os [0:20].

## Vereditos

| Filho | Máquina | Veredito | Checks | Defeitos |
|---|---|---|---|---|
| 0200103e | `<CleanupDemoLobbyAsync>d__9` | **accept-partial** | 60/1/0 | D-3e-1 (minor) |
| 0200103f | `<CreateInstance>d__6` | **accept** | 61/0/0 | — |
| 02001040 | `<CreateLobby>d__11` | **accept** | 61/0/0 | — |
| 02001041 | `<DeleteInstance>d__7` | **accept** | 61/0/0 | — |
| 02001042 | `<GetAvailableLobbies>d__10` | **accept-partial** | 62/0/0 | D-42-1 (minor) |
| 02001043 | `<GetPlayerFromAnonymousLoginAsync>d__13` | **accept-partial** | 58/1/2 | D-43-1 (minor) |
| 02001044 | `<Init>d__8` | **accept-partial** | 58/1/2 | D-44-1 (minor) |
| 02001045 | `<JoinLobby>d__12` | **accept-partial** | 58/1/2 | D-45-1 (minor) |
| 0200104e | `<WaitingForPlayers>d__89` | **accept-partial** | 58/1/2 | D-4e-1 (minor) |
| 02001060 | `<SignUserWithCustomTokenWithAutoRefresh>d__31` | **accept-partial** | 57/2/2 | D-60-1, D-60-2 (minor) |

Totais: **accept 3, accept-partial 7, pending 0**. Checks: **594 PASS / 7 FAIL / 10 N/A**.
Nenhum filho vira `done`: o claim máximo em todos é `pending_candidate` (U1,U3) ou
(U12,U3) no 02001060. Nenhum `done` proposto em nenhum pacote.

## Defeitos e fix-ups (todos minor, todos com fix-up exigido antes da proposta)

- **D-3e-1 (0200103e):** a citação "Review wording (verbatim from …rereview_sub-batch-18.json)"
  traz o texto da revisão ORIGINAL — o motivo da re-revisão é outro texto (D5, em português).
  Fix-up: corrigir o rótulo para `review_sub-batch-18.json` (1 linha). A citação de veredito
  em result.json (rereview, accept-partial) está correta.
- **D-42-1 (02001042):** `prior_work.reviewer` = "not recorded in review_sub-batch-19.json",
  mas o revisor está atestado em `review_notes_sub-batch-19.md` ("independent-review-sub-batch-19")
  e é o que os outros 5 filhos sb19 citam. Fix-up: alinhar o campo (1 linha).
- **D-43-1 / D-44-1 / D-45-1 / D-4e-1 / D-60-1 (grupo B, sistemático, trabalhador 2):**
  `_evidence.json` base sem `shard_sha256` (result.json o carrega); `shard_counts` como string
  `"353/0/97/0/0/450"` em vez do dict do grupo A; sem `queue_counts`/`drift_note`. Valores
  presentes corretos. Fix-up: incluir `shard_sha256` no base de `_evidence.json` e normalizar
  `shard_counts` para dict (ou registrar a forma string como padrão do lote).
- **D-60-2 (02001060):** divergência de linhas não documentada — o prévio declara a struct em
  131–143; a re-medição por contagem de chaves dá 131–144 (chave de fechamento na linha 144,
  linha 143 em branco). O valor registrado [131,144] está CORRETO; falta o registro da
  divergência, como o trabalhador 1 fez no 02001041. Fix-up: linha DIVERGÊNCIA em notes.md.

## Divergências apuradas

- **02001041 — confirmada e corretamente registrada pelo trabalhador 1:** notas prévias
  55–65; re-medição 55–66 (declaração 55, `}` 66, linha 65 em branco). O valor do lote 27
  está correto; o prévio estava off-by-one. Veredito `accept`.
- **02001060 — mesma classe, NÃO registrada:** prévio 131–143; re-medição 131–144
  (declaração 131, `}` 144, linha 143 em branco). Valor do lote 27 correto; falta o registro
  (D-60-2). Todos os demais filhos: prévio e re-medição coincidem.

## Verificado e conforme (amostra)

- DiffableCs: SHA-256, blob SHA e tamanho recomputados; declaração, campos/offsets,
  interfaces, link ao método declarante e stub vazio de MoveNext conferem nos 10.
- Prévios byte-idênticos aos originais batch-04/sub-batch-18|19; vereditos `accept-partial`
  re-lidos nos JSONs citados (sb18: review para 3f/40/41, rereview para 3e; sb19: review,
  sem rereview); bloqueadores U1 (9 filhos) / U12 (02001060) confirmados.
- `blocking_unknowns[]` = [primário, U3] nos 10; U3 como bloqueador (regra lote 26) aplicado
  inclusive ao iterador 0200104e, com justificativa coerente (scheduler de coroutine).
- U<n> com definição única no prévio; nenhum hex escrito à mão; nenhum `file_offset` ou
  recount strict-taken/RET reivindicado; claim ↔ result ↔ notes consistentes.
- "Nenhum outro trabalho prévio" (lotes 02/03/20–24/25/26): conferido — nenhum pacote desses
  filhos existe fora do batch-04.

## Observações (não alteram vereditos)

- Citações "Review wording" de 0200103f/40/41 omitem o prefixo "Partial contract, pending justified: ";
  o corpo citado é verbatim do arquivo citado. Trivial.
- D4 (sb18 grupo D; sb19 grupo A) não é mencionada nas notes de 0200103e/3f/40/41/42; está
  documentada no próprio arquivo de revisão citado. Trivial.
- "merge PR #293" nas notes do grupo B não é verificável a partir de arquivos em disco; o SHA
  da base é consistente nos 10 pacotes, no build script e no STATUS.md.
