# Re-revisão independente — fix-up F-DEL-1 (T023/DELEGATES/layout, Onda A)

- **Filho:** T023/DELEGATES/layout
- **Veredito proposto (filho):** accept-partial
- **Veredito da revisão original:** accept-partial (mantido)
- **Veredito adjudicado nesta re-revisão:** **accept-partial (mantido)**
- **Re-revisor:** distinto do autor do fix-up e da revisão original; julgado
  pelos arquivos em disco, com re-derivação própria.
- **Base:** main rev 2379 (índice rev 2379, conforme `review.json`).
- **Escopo desta re-revisão:** o fix-up F-DEL-1 (correção do rótulo D-DEL-1
  em `docs/RECON_STAGE_DELEGATE_INVOKE.md`) e a adjudicação do veredito do
  filho. O trabalho do filho não foi alterado pelo fix-up.
- **Defeito em questão (D-DEL-1, confirmado pela revisão original):** o doc
  de Stage rotulava `+0x40` como `m_target` — errado; `+0x40` é
  `method_code` (token `0x04000680`), `m_target` é `+0x20` (token
  `0x0400067c`), `method` é `+0x28` (token `0x0400067d`).

## 1. Checks re-derivados (parser próprio, escrito do zero para esta re-revisão)

Script: `rereview_meta.py` (nesta pasta). Não reutiliza scripts do filho,
da revisão original nem do fix-up.

| # | Check | Resultado |
|---|-------|-----------|
| R1 | `global-metadata.dat` local: SHA-256 `1ea14cf5…243467bc6`, 16.072.324 bytes, assinatura `0xfab11baf`, versão 31 | PASS |
| R2 | Header re-lido como pares (offset, byte-size): string offset 760.908; fields offset 11.131.224 (1.053.108 bytes = 87.759 campos, stride 12); typeDefinitions no par de índice 19: offset 13.383.856, 1.483.592 bytes = 16.859 linhas × 88; contiguidade verificada (interfaceOffsets termina em 13.383.856; typeDefinitions termina em 14.867.448 = offset do par seguinte) | PASS |
| R3 | Stride de `Il2CppTypeDefinition` determinado empiricamente (84/88/92/96 testados contra a linha 6708): só **88** resolve `System.MulticastDelegate` (linha 6687 resolve `System.Delegate`); 84/92 dão lixo, 96 resolve outro tipo | PASS |
| R4 | `System.Delegate` = type 6687, fieldStart 46687, field_count 13; `System.MulticastDelegate` = type 6708, fieldStart 46733, field_count 1. Ambiguidade de posição do field_count (word 17 low16 vs word 18 high16, ambas 13 para Delegate) desambiguada por MulticastDelegate (só word 17 low16 = 1) | PASS |
| R5 | Ordem completa dos 13 campos lida da tabela `fields` (stride 12, token em +8; ordem nameIndex/typeIndex validada pelos nomes legíveis): `method_ptr` +0x10 (`0x0400067a`), `invoke_impl` +0x18 (`0x0400067b`), **`m_target` +0x20 (`0x0400067c`)**, **`method` +0x28 (`0x0400067d`)**, `delegate_trampoline` +0x30, `extra_arg` +0x38, **`method_code` +0x40 (`0x04000680`)**, `interp_method` +0x48, `interp_invoke_impl` +0x50, `method_info` +0x58, `original_method_info` +0x60, `data` +0x68, `method_is_virtual` +0x70 (`0x04000686`); tokens densos `0x0400067a`–`0x04000686` | PASS |
| R6 | `MulticastDelegate.delegates[]` = +0x78, token `0x040006a8` (1 campo) | PASS |
| R7 | Tabela re-derivada **idêntica** à do `notes.md`/`result.json` do filho, à da revisão original (D2) e à do `fixup.md` §2 — três derivações independentes concordam exatamente | PASS |

Conclusão da re-derivação: **+0x40 = `method_code` (7º campo);
`m_target` = +0x20 (3º campo); `method` = +0x28 (4º campo)**. D-DEL-1
confirmada por terceira derivação independente. Os offsets seguem da ordem
declarada com header `Il2CppObject` de 0x10 e campos pointer-sized
(0x10 + k×8); o metadata não guarda offsets — premissa registrada, não
assumida como fato do metadata.

Notas de método (armadilhas encontradas e resolvidas no meu parser, sem
copiar as do fix-up): (a) a lista pública de pares do header tem um par a
mais antes de typeDefinitions nesta build — o par correto é o de índice 19,
identificado pela contiguidade e pela aritmética 16.859×88; (b) o segundo
elemento dos pares é byte-size, não contagem; (c) nameIndex é offset de byte
relativo ao início da tabela de strings, não índice numa tabela de offsets.

## 2. Diff conferido (original → corrigida)

- Original: `~/workspace/avtrwolrdcraft-t026/t024-reconciliation/docs-review/RECON_STAGE_DELEGATE_INVOKE.md`,
  SHA-256 `0af6bab0cb2ce6e7f7b2d434166f79f49e0e6cf9c8d4e7e0e306126a814e4e9a`
  — **intacto** (igual ao SHA no `base_T023.json`, input_refs do filho).
- Corrigida: `~/workspace/avtrwolrdcraft-t026/t023-onda-a/fixups/DELEGATES-F-DEL-1/RECON_STAGE_DELEGATE_INVOKE.md`,
  SHA-256 `b47a7328807bee0140fb162d731208feceeb2fc452394d3a5c69a936eb038bee`
  — igual ao SHA declarado no `fixup.md` §3.
- `diff`: **só a linha 36 → linhas 36–37**; 50 → 51 linhas.
  Linhas 1–35 byte-idênticas; linhas 37–50 do original byte-idênticas às
  linhas 38–51 da corrigida (verificado por `cmp`).
- Conteúdo da mudança: linha 36 passa a rotular `+0x40` como `method_code`
  (7º campo, token `0x04000680`) e `+0x28` como `method` (4º campo, token
  `0x0400067d`); linha 37 (nova) registra `m_target` = `+0x20` (3º campo,
  token `0x0400067c`), nunca carregado pelo idioma, que carrega
  `(method_code, method)` em `(x0, x1)`.

| # | Check | Resultado |
|---|-------|-----------|
| D1 | Diff mínimo: só linha 36 → 36–37; resto byte-idêntico; 50 → 51 linhas | PASS |
| D2 | Original intacto (SHA `0af6bab0…`, igual ao `base_T023.json`) | PASS |
| D3 | SHA da corrigida igual ao declarado no `fixup.md` (`b47a7328…`) | PASS |

## 3. Varredura de resíduos (cópia corrigida)

| # | Check | Resultado |
|---|-------|-----------|
| S1 | `grep -c "0x40.*m_target\|m_target.*0x40"` na corrigida: **0** — nenhuma associação de `+0x40` com `m_target`, nem sob grep ingênuo por linha | PASS |
| S2 | `m_target`: só na linha 37; `+0x40` nas linhas 17, 31, 32 (instruções/offsets sem rótulo, intactas) e 36 (como `method_code`); `method_code` nas linhas 36 e 37 | PASS |
| S3 | Multiset hex original → corrigida: **nada removido**; adicionados só `0x20` (×1), `0x0400067c` (×1), `0x0400067d` (×1), `0x04000680` (×1) — exatamente os itens exigidos pela correção | PASS |
| S4 | Nenhum offset/endereço/contagem mudou: `467` 1→1; `0x2072b70`/`0x2072ba0`/`0x2072bd0` 1→1 cada; `0xb8` 1→1; `0x18` 5→5 | PASS |

Julgamento de redação (linha 37, segunda oração): "A redação anterior deste
doc atribuía a `m_target` o offset de `method_code`." Essa oração vincula
`m_target` ao offset de `method_code` **em prosa histórica, explicitamente
marcada como a redação anterior superseded** — não re-afirma o mapeamento
errado e não escreve o literal `+0x40` junto a `m_target`. Aceito como
escolha documentada (a trilha de auditoria do que mudou fica no doc; o
antes/depois literal está no `fixup.md`). Uma leitura mais estrita preferiria
omitir a oração, mas isso apagaria o registro da correção no próprio doc.

Imprecisão menor no `fixup.md` §5 (não no doc corrigido): o resumo de
ocorrências de `+0x40` lista só as linhas 31 e 36, omitindo as linhas 17 e
32 (instruções sem rótulo) — mas a tabela do §1 lista 17 e 32 corretamente,
e a conclusão de resíduos (S1) está correta. Não-material.

## 4. Observações fora de escopo (resíduo documentado, não bloqueio)

O mesmo rótulo errado vive em dois outros artefatos, fora do escopo deste
fix-up (que cobre só o doc de Stage). Verifiquei as cópias locais:

- `tools/recon_stage_dispatch.py` (cópia local em
  `t021-onda-a/inputs/tools/recon_stage_dispatch.py`): comentário nas linhas
  33–36 ("m_target / method triad"), `DELEGATE_FIELD_OFFSETS =
  {"invoke_candidate": 0x18, "arg0_candidate_target": 0x40,
  "arg1_candidate_method": 0x28}` (linha 38 — a chave
  `arg0_candidate_target` embute o rótulo errado) e o texto de rótulo
  candidato na lista de unknowns.
- `reports/recon/stage_dispatch.json` (cópia local em
  `t024-reconciliation/evidence-review/stage_dispatch.json`, linha 175,
  SHA `4910504a…44e8206` = SHA do `base_T023`): "Whether
  delegate+0x18/+0x40/+0x28 are exactly Il2CppDelegate.invoke_impl/m_target/
  method (or differently-named fields with the same offsets) is a candidate
  label from the public IL2CPP ABI shape…".

Avaliação de impacto neste filho: **nenhum artefato do filho é afetado**.
O filho leu o `.py` antes de usar e usou dele `STAGES`, `IDIOM_WORDS` e
`scan_idiom` — valores de offset, não rótulos; a chave
`arg0_candidate_target` não ocorre em nenhuma linha do trabalho nem da
revisão do filho (grep: 0 ocorrências); os valores do dicionário (0x18,
0x40, 0x28) são os offsets medidos, corretos. O `stage_dispatch.json` foi
usado pelo filho só pela contagem (467 ocorrências, já re-medida pela
revisão original, D4) — o texto do rótulo não altera a contagem. Corrigir o
`.py` (identificador de código, não só texto) e o `.json` (relatório
versionado por SHA) é outro fix-up; fica registrado para o montador.

## 5. Resíduo editorial (não-bloqueante) — R-FDEL-1

Os dois bullets corrigidos (linhas 36–37) continuam sob a seção
`## O que continua candidato, não provado`, mas o bullet 36 já não afirma
status de candidato para os rótulos — afirma corroboração pela ordem dos
campos no metadata desta build. Há uma inconsistência leve entre o título
da seção e o conteúdo do bullet. O `fixup.md` §1 já sinaliza a opção de
mover os bullets para a seção de provados e justifica não ter movido para
manter o diff mínimo. **Decisão desta re-revisão:** aceito a escolha de
diff mínimo; o texto dos bullets é autocontido e correto, e a seção ainda
contém outros itens genuinamente candidatos. Recomendação ao coordenador:
ao montar a proposta, mover os dois bullets para a seção de provados se
quiser coerência de seção — opcional, não exigido para adjudicar.

## 6. Veredito adjudicado

**accept-partial mantido.**

Fundamento: D-DEL-1 confirmada por terceira derivação independente (R1–R7);
o fix-up corrige exatamente o rótulo errado e nada mais (D1–D3, S1–S4); o
original segue intacto; os resíduos fora de escopo não afetam nenhum
artefato deste filho. Não há fundamento novo para promover (os resíduos do
filho R-DEL-1/R-DEL-2 — campos sem uso observado em assembly e
`delegates[]` sem caminhada observada — seguem como estavam; R-DEL-3 já
resolvido pelo cross-check do dicionário em 2026-12-20) nem para rebaixar
(o erro de rótulo vivia no doc de Stage, não no filho, e foi corrigido
contra o metadata).

## 7. Restrições cumpridas

- Repo não clonado; repo inteiro não baixado (nenhum fetch remoto nesta
  re-revisão — o SHA do arquivo vivo já constava no `fixup.md` e não foi
  re-verificado por rede; a adjudicação usa as cópias locais com SHAs
  fixados no `base_T023.json`).
- Nada lido/executado em `~/workspace/avtrwolrdcraft`; nenhum `git` lá.
  Nenhum código do repo executado — só o meu parser do `.dat` e greps.
- Nada escrito no GitHub. Nada marcado done. Original preservado intacto.
- Sem HTTP 429 (nenhuma requisição HTTP).
