# Re-revisão independente dos fix-ups do revisor 1 (grupos A+B) — T026 lote 27

Re-revisor distinto do autor dos fix-ups e do revisor 1. Método: re-derivação própria
a partir dos arquivos em disco — SHA-256 e recontagem de estados dos arquivos vivos,
leitura direta das fontes citadas, e diff próprio `before/` → `children/` (não o
relatório do trabalhador). Nenhuma escrita no GitHub, nenhum clone, nenhum código do
repo executado, nada em `~/workspace/avtrwolrdcraft`.

Base re-derivada por conta própria:
- `live_T026.json`: SHA-256 `5b01cfee3a2faea81ed6e90376f81996a8ddbd1b551696a6f60cfd5032c81a93`
  (recomputado com `sha256sum`); recontagem por `state` das 450 tarefas: done 353,
  pending 97, total 450 — confere com o campo `counts` do arquivo. O mesmo SHA está
  pinado em `live_index.json → shards.T026.sha256` (segunda fonte independente).
- `live_index.json`: `revision` 2405; campo `counts` 743/11/175/20/1/950. As contagens
  do índice foram verificadas contra o campo `counts` do próprio arquivo — os shards
  do índice não carregam contagens, então recontagem integral do índice não foi
  possível (limitação registrada, não falha: o campo é a fonte autoritativa usada
  pelo pacote).

## Vereditos finais adjudicados

| Filho | Máquina | Defeito(s) | Veredito final |
|---|---|---|---|
| 0200103e | `<CleanupDemoLobbyAsync>d__9` | D-3e-1 | **accept** |
| 02001042 | `<GetAvailableLobbies>d__10` | D-42-1 | **accept** |
| 02001043 | `<GetPlayerFromAnonymousLoginAsync>d__13` | D-43-1 | **accept** |
| 02001044 | `<Init>d__8` | D-44-1 | **accept** |
| 02001045 | `<JoinLobby>d__12` | D-45-1 | **accept** |
| 0200104e | `<WaitingForPlayers>d__89` | D-4e-1 | **accept** |
| 02001060 | `<SignUserWithCustomTokenWithAutoRefresh>d__31` | D-60-1, D-60-2 | **accept** |

**7 accept, 0 accept-partial, 0 pending.** Todos os 7 vereditos originais
(accept-partial, por defeitos minor) são elevados a accept: cada fix-up foi
verificado correto e completo, sem defeito material restante.

## Checks por fix-up (re-derivação própria)

### D-3e-1 (0200103e) — rótulo da citação
- notes.md:39 agora cita `review_sub-batch-18.json` (antes `rereview_…`). PASS
- A citação exata (368 caracteres) ocorre verbatim em
  `batch-04/review/review_sub-batch-18.json`. PASS
- A mesma citação NÃO ocorre em `batch-04/review/rereview_sub-batch-18.json`. PASS
- `result.json` `verdict_source` segue `rereview_sub-batch-18.json` (accept-partial),
  não tocado — correto. PASS
- notes.md:31 (distinção original vs re-revisão) não tocado. PASS
- Diff próprio before→atual: exatamente +1/−1 nessa linha. PASS

### D-42-1 (02001042) — `prior_work.reviewer`
- `result.json` agora traz `"independent-review-sub-batch-19"`. PASS
- Fonte: `batch-04/review/review_notes_sub-batch-19.md`, linha 5
  (`Revisor: independent-review-sub-batch-19`); linha 6 inclui o 02001042 no escopo. PASS
- Valor idêntico ao dos outros 5 filhos sb19 (02001043/44/45/4e/60). PASS
- `review_sub-batch-19.json` de fato não tem campo `reviewer`
  (chaves: base, counts, date, divergences_minor, method, rejects, verdicts) — logo
  notes.md:30 segue correto no seu escopo e não precisava mudar. PASS
- Varredura: `"not recorded"` → 0 ocorrências em 02001042. PASS
- Diff próprio before→atual: exatamente +1/−1. PASS

### D-43-1 / D-44-1 / D-45-1 / D-4e-1 / D-60-1 (grupo B) — normalização do `base`
Para cada um dos 5 filhos, verificado por conta própria:
- `shard_sha256` = SHA-256 recomputado de `live_T026.json`. PASS
- `shard_counts` dict {353, 0, 97, 0, 0, 450} = recontagem por `state` do shard vivo. PASS
- `queue_counts` {743, 11, 175, 20, 1, 950} = campo `counts` de `live_index.json`. PASS
- `base` de `result.json` EXATAMENTE igual ao do grupo A (0200103e) — valores E ordem
  de chaves (`shard` antes de `shard_revision`). PASS
- `base` de `_evidence.json` EXATAMENTE igual ao do grupo A — valores E ordem de
  chaves; `shard_sha256` presente após `shard_revision`. PASS
- `drift_note` verbatim idêntico ao do grupo A (coberto pela igualdade dos `base`). PASS
- Diff próprio before→atual: só o `base` mudou em cada arquivo (+18/−2 em
  `result.json`, +2/−1 em `_evidence.json`); nenhum outro valor medido alterado. PASS
- Prosa `contagens 353/0/97/0/0/450` em notes.md:6 não alterada (é prosa, não o campo). PASS

### D-60-2 (02001060) — linha DIVERGÊNCIA
- Linha adicionada em notes.md:12, após `Machine struct: lines 131-144.` PASS
- Verificação própria em `prior-batch-04/02001060/owner.cs` (SHA-256
  `7f4f2889580aacdfe51fef1d452c011f8567dde2b39c154f1132494c95a26707`, confere com o
  registrado): declaração na linha 131, `}` na linha 144, linha 143 em branco. PASS
- Notas prévias declaram 131–143 (`prior-batch-04/02001060/notes.md`, linhas 28 e 30;
  o travessão é en-dash, por isso um grep por `131-143` não acha). PASS
- Valor registrado [131,144] correto e não alterado. PASS

## Verificação global pós-fix-ups
- Os 11 JSONs editados passam em `json.load`. PASS
- Nenhum filho vira `done`: `claim.json → status` é `pending_candidate (U1, U3)` nos
  6 filhos U1 e `pending_candidate (U12, U3)` no 02001060; nenhum `claim.json` foi
  editado (não consta nos diffs). PASS
- `"shard_counts": "353/0/97/0/0/450"` (string) → 0 ocorrências no grupo B. PASS
- `rereview_sub-batch-18` restante no 0200103e só em notes.md:31 (correto) e
  `result.json` `verdict_source` (correto). PASS

## Divergências / observações (não alteram vereditos)
1. `review_notes_sub-batch-19.md` NÃO está em `batch-27/prior-batch-04/` (só há os
   subdiretórios dos filhos); está em `batch-04/review/review_notes_sub-batch-19.md`.
   O valor aplicado foi confirmado por essa fonte + pelos 5 irmãos sb19. É uma
   divergência de layout do pacote, não um defeito do fix-up.
2. A forma string de `shard_counts` estava no `result.json` do grupo B, não no
   `_evidence.json` (que simplesmente não tinha o campo) — o fix-up foi aplicado onde
   o campo de fato estava, mais o `shard_sha256` no `base` do `_evidence.json`.
3. Limitação: contagens do índice (743/11/175/20/1/950) verificadas contra o campo
   `counts` de `live_index.json`; recontagem integral do índice não foi possível
   porque os shards do índice não carregam contagens. As contagens do shard T026
   foram recontadas integralmente (353 done / 97 pending / 450).

## Defeitos restantes
Nenhum. Nenhum fix-up prescrito.
