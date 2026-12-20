# Revisão independente — T024/GENERICS/invokers-rgctx

**Veredito: accept** (trabalhador propôs accept).
Revisor independente; arquivos do trabalhador só lidos; nada escrito no GitHub.

## Método da revisão

`CodeRegistration` (0x3f9a2d0, 17 qwords), `MetadataRegistration` (0x40d10c0),
tabela CGM (0x4276ef8, 96 módulos), tabela global de invokers (16.451) e todas as
15.458 entradas RGCTX re-lidas do `.so` com script próprio e mapa RELA
(`review/check_c23.py`, `ev_c3.json`, `ev_c3b.json`).

## Checks

| Check | Resultado |
|---|---|
| CodeRegistration: 71 / 75.683 / 16.451 / 2.701 / 638 / 96 (+ ponteiros) | PASS |
| MetadataRegistration: 13.115 / 9.494 / 75.923 / 46.980 / 97.827 / 16.859 / 16.859 | PASS |
| Módulos 96/96 (counts + vaddr); soma methodPointerCount = 120.743; 4 com 0 métodos | PASS |
| invoker_map 120.743; índices em faixa; amostra 500/500 vs tabela global; invokerIndices[0:5] conferem | PASS |
| Invokers 16.451/16.451 executáveis, 0 nulos (tabela lida integralmente) | PASS |
| Uso: módulos 8.264, specs 9.128, só-specs 8.183, só-módulos 7.319, sem uso [914, 2264, 6830, 8090] | PASS |
| Cross-check filho 2: 241 iguais / 75.682 diferentes (join correto dá o mesmo) | PASS |
| RGCTX: CLASS 8.154, METHOD 6.637, CONSTRAINED 408, TYPE 259, ARRAY 0 | PASS |
| RGCTX ranges: 2.386, particionam [0, 15.458), 0 problemas | PASS |
| RGCTX decodificação completa: 15.458 entradas, 0 ruins; CONSTRAINED 408/408 (313 Def + 95 Ref) | PASS |
| staticConstructorTypeIndices: 2/96 não-nulos (9 + 71 entradas) | PASS |

## Defeitos

Nenhum.

## Observações

- O1: o cross-check usa `r["index"]` em vez de `r["generic_method_index"]` como chave
  em `spec_to_mdi`. Os números verificam idênticos pelo join correto neste build
  (241/75.682, mesmo conjunto de matches), mas a chave deve ser corrigida — o
  resultado correto hoje depende de coincidência estrutural (matches só com invoker 0).
- O2: `map_slot_equals_image_index` False em 94/96 — ordem CGM ≠ ordem das imagens;
  esperado, não é divergência.

## Pendente para accept

Nenhum.
