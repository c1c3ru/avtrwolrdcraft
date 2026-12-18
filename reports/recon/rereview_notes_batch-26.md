# Re-revisão — LOTE 26 do T026 (fix-up de 02001033)

Re-revisor independente (distinto do revisor original e dos 4 trabalhadores).
Julgamento pelos arquivos em disco. Nenhuma escrita no GitHub; repo não
clonado; nenhum código do repo executado.

## O fix-up está correto? Sim.

A revisão independente exigia uma única correção em
`children/02001033/notes.md`, linha 38: trocar "The other unknowns (U1/U2
unidentified helpers, …)" por "The other unknowns (U2 unidentified helpers,
…)", porque U1 é o próprio `blocking_unknown` do filho.

Verificado em disco:

- **(a)** A linha 38 agora diz, verbatim: "The other unknowns (U2
  unidentified helpers, U3 scheduler semantics, U4 un-disassembled callee
  bodies)".
- **(b)** U1 não aparece mais entre "the other unknowns" em nenhum ponto do
  arquivo — há uma única ocorrência de "other unknowns" (linha 38), listando
  U2/U3/U4. As 6 menções restantes a U1 são todas legítimas: citação da
  revisão prévia (linha 31), título "Blocking unknown — why U1" (linha 35),
  a citação verbatim (linha 37), a justificativa que nomeia U1 como o único
  bloqueador (linha 38, fora do parêntese), a nota de resolução (linha 39)
  e o status `pending_candidate (U1)` (linha 43).
- **(c)** O restante do arquivo está intacto e coerente (43 linhas): evidência
  DiffableCs (MPHost.cs, 6037 bytes, blob `59275e78c352`, linhas 74–87,
  MoveNext linha 82 stub, AsyncStateMachine linha 188 / método declarante
  linha 189), limites, prior work (batch-04 sub-batch 18) e status. A
  citação verbatim de U1 (linha 37) foi conferida caractere a caractere
  contra `prior-batch-04/02001033/result.json` (`unknowns[0].unknown`):
  idêntica, 423 caracteres.

## result.json / claim.json de 02001033 — não alterados

Re-medição completa contra os valores registrados na revisão independente:
`evidence/MPHost.cs` com 6037 bytes, SHA-256
`ba5e6330f0fd8f04bb8349d56b0105dd8ca606df9f2733a4e262a5405da933b9` e blob
`59275e78c3522464768161826dc56aab083fb621` — todos batem com `result.json` e
`_evidence.json`; linhas [74, 87], MoveNext 82, AsyncStateMachine 188/189;
`claim.json` com status `pending_candidate (U1)` e `blocking_unknown` U1;
`result.json prior_work` com veredito `accept-partial` e bloqueador U1; os 8
arquivos de `prior_work.files` conferem byte a byte + SHA-256 com as cópias
carregadas em `prior-batch-04/02001033/`. Ressalva de método: não existe
snapshot pré-fix de `result.json`/`claim.json` em disco, então "não
alterado" é estabelecido por esta re-medição completa contra os valores
registrados na revisão — não por diff de bytes. A única mudança textual do
pacote é o parêntese da linha 38 de `notes.md`.

## Veredito de 02001033 — muda: accept-partial → accept

Adjudicação: a revisão atrelou o `accept-partial` de 02001033 a exatamente
uma causa documentada — o defeito de prosa da linha 38 ("Parcial (menor,
documentado, 1 defeito de prosa)") — com as 49 checagens mecânicas em PASS
e 0 FAIL. O fix-up elimina essa única causa. O veredito prévio
`accept-partial` com bloqueador U1 é uma propriedade do contrato prévio,
não da qualidade deste pacote: os 15 filhos `accept` compartilham a mesma
propriedade (cada um carrega um veredito prévio `accept-partial`, continua
pending e nomeia um bloqueador). Não resta, portanto, fundamento para
parcialidade. "Accept" aqui significa que o pacote é aceito como transporte
fiel do contrato prévio parcial — o filho continua `pending_candidate (U1)`
e nenhum lifecycle é certificado.

## Integridade final do lote (spot-check)

- 20 diretórios `children/<filho>/`, cada um com os 4 arquivos
  (`result.json`, `claim.json`, `_evidence.json`, `notes.md`).
- 20 diretórios `prior-batch-0X/<filho>/`: prior-batch-02 (1: 02000698),
  prior-batch-03 (11), prior-batch-04 (8, incluindo 02001033).
- 16 arquivos em `evidence/`.
- 62 arquivos JSON do lote parseiam (children + review), 0 falhas.
- Totais da revisão independente confirmados por releitura de
  `review_batch-26.json`: 15 accept, 5 accept-partial, 0 reject; 972 checks
  PASS, 0 FAIL, 8 N/A.

## Vereditos finais (20 filhos)

| Veredito | Filhos |
|---|---|
| accept (16) | 0200043e, 02000483, 0200051d, 02000536, 02000537, 02000539, 0200053d, 0200053f, 02000574, 02000698, 02001022, 02001024, 02001025, 02001031, 02001032, **02001033** (era accept-partial; fix-up aceito) |
| accept-partial (4) | 0200056f (slot único não expressa o segundo gate co-igual U7), 02000579, 02000581, 02000585 (`blocking_unknown` null documentado — o slot único não expressa o conjunto bloqueador) |
| reject (0) | — |

## Mais algum defeito? Não.

Nenhum outro defeito encontrado na re-revisão. As observações opcionais da
revisão original (assentar a regra do bloqueador scheduler para o lote 27;
considerar um campo `blocking_unknowns` para os filhos null) continuam
válidas como trabalho futuro, mas não são defeitos deste lote.

**Lote fechado: 16 accept, 4 accept-partial, 0 reject.**

## Arquivos desta re-revisão

- `review/rereview_batch-26.json` — veredito do fix-up, checks F1–F6,
  spot-check de integridade I1–I5, vereditos finais dos 20 filhos.
- `review/rereview_notes_batch-26.md` — este arquivo.
