# T022/REVIEW/T013-X: revisão independente do cruzamento T013 × T022 (#187)

Re-hash a partir dos 3 payloads dos APKs do T001 (`tools/recon_t022_review_t013x.py`).

## Contagens

| Contagem | Agora | Proposta |
|---|---:|---:|
| apks | 3 | 3 |
| zip_entries | 201 | 201 |
| classified | 78 | 78 |
| unknown | 123 | 123 |
| elfs | 5 | 5 |
| elf_bytes | 95076360 | 95076360 |

Divergências entre o re-hash e o inventário: **0**.

## Veredito por item

| Item | Veredito |
|---|---|
| R5.1 — Os 2 insumos do T022 ancorados no inventário físico | **accept** |
| R5.2 — Os 3 APKs inventariados (201/201) | **accept** |
| R5.3 — Os 5 ELFs e o metadata | **accept** |
| R5.4 — As 123 entradas unknown | **accept-partial** |
| R5.5 — O datapack | **accept-partial** |

## Limites

Não certifica os gaps R6, o pai T022 nem conteúdo interno de UnityFS ou asset. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a decisão sobre a fila.
