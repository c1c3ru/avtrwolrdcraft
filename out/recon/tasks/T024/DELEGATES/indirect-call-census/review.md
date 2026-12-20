# Revisão independente — T024/DELEGATES/indirect-call-census

**Veredito: accept** (trabalhador propôs accept).
Revisor independente; arquivos do trabalhador só lidos; nada escrito no GitHub.

## Método da revisão

Varredura própria do padrão exato de 16 bytes e da varredura generalizada
(fórmulas de palavras re-derivadas do idioma), disassembly com capstone próprio,
recontagem de donos (maior start ≤ site, via `metadata_methods.jsonl`) e verificação
por disassembly da origem da base (`review/check_c4.py`, `ev_c4.json`).

## Checks

| Check | Resultado |
|---|---|
| Varredura exata: 467 hits, conjunto idêntico ao trabalhador | PASS |
| Disassembly: 467/467 decodificam como o idioma exato | PASS |
| 3 BLRs LoadScene presentes (sites 0x2072b64/94/c4) | PASS |
| Varredura generalizada: 505 hits; 10 pares, distribuição exata; conjunto idêntico | PASS |
| Donos: 467/467 iguais; 85 sem dono; 282 nomes distintos; top idêntico | PASS |
| Origem da base: field-load 379, other-write 3, unknown 85; amostra field-load 30/30; 3 spill reloads verificados por disassembly | PASS |
| Extents: dentro 235, sem extent 232; is_loadscene_site 3 | PASS |
| file_offset: delta 0x4000 no segmento executável (PHDR próprio) | PASS |

## Defeitos

Nenhum.

## Observações

- O1: alvos seguem unknown estaticamente (runtime-only) — conforme o acceptance.
- O2: rótulos `delegate+0x18/+0x40/+0x28` seguem candidatos, não confirmados.
- O3: 85 hits sem dono e 232 sem extent — dono best-effort nesses casos.

## Pendente para accept

Nenhum.
