# Revisão independente — T023/DELEGATES/layout

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo B, Onda A); julgado pelos arquivos em disco, com re-derivação própria.
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| D1 | `Delegate.cs` lido diretamente: `m_target` +0x20, `method` +0x28, `method_code` +0x40, 13 campos +0x10–+0x70 | PASS |
| D2 | Metadata (parse próprio do `.dat`, fieldStart/fieldCount re-derivados): `Delegate` typedef 6687, 13 campos, nomes/ordem exatos, tokens 0x0400067a–0x04000686; `m_target` 3º campo, `method` 4º, `method_code` 7º | PASS |
| D3 | `MulticastDelegate`: 1 campo `delegates`, token 0x040006a8; `.cs` +0x78 | PASS |
| D4 | Idioma de invoke re-contado por word-scan próprio (4 words exatas, segmentos LOAD executáveis): **467** ocorrências; 3 starts de Stage no conjunto | PASS |
| D5 | Words dos 3 estágios re-lidas do `.so` (delta 0x4000): 0x2072b64 `0xf9400d09`, 0x2072b68 `0xf9402100`, 0x2072b6c `0xf9401501`, 0x2072b70 `0xd63f0120`; Stage2/Stage3 starts presentes; `static_fields` `ldr x8,[x0,#0xb8]` em 0x2072b58/0x2072b88/0x2072bb8 | PASS |
| D6 | Nenhum alvo por site presumido por nome; targets runtime-unknown registrado | PASS |
| D7 | Resíduos R-DEL-1 (10/13 campos sem uso em assembly), R-DEL-2 (`delegates[]` sem caminhada observada) registrados | PASS |

## Achado material adjudicado — D-DEL-1: CONFIRMADO

A correção do trabalhador é real e independente das fontes dele:

- Pelo `Delegate.cs` + metadata (D1, D2), **+0x40 = `method_code`**,
  **+0x28 = `method`**, **+0x20 = `m_target`**.
- O rótulo candidato do doc de Stage (+0x40 = `m_target`) está **errado**.
- O idioma carrega `(method_code, method)` em `(x0, x1)` e faz `blr x9`
  (`invoke_impl`, +0x18); `m_target` (+0x20) **não é carregado** pelo idioma
  em nenhuma das 467 ocorrências.
- Os offsets medidos não mudam; só o rótulo. Registrar a correção; não
  rebaixar o filho por ela — o achado é mérito do trabalho, não defeito.

## Defeitos

Nenhum defeito material no filho. (O rótulo errado vive no doc de Stage, não
neste filho.)

## Fix-ups prescritos

- **F-DEL-1 (doc, dono da Onda B / dono do Stage doc):** corrigir o rótulo
  candidato em `RECON_STAGE_DELEGATE_INVOKE.md`: +0x40 = `method_code`
  (não `m_target`); +0x20 = `m_target` (não carregado pelo idioma).
  Não alterar os offsets medidos nem este filho.

## Motivo do veredito

Contrato Delegate/MulticastDelegate declarado no Cpp2IL e corroborado por
nome/ordem/token no metadata; idioma re-medido em 467/467; D-DEL-1 confirmada
independentemente. Parcial pelos resíduos R-DEL-1/R-DEL-2 (campos sem uso em
assembly observado).
