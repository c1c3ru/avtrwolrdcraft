# Revisão independente — T024/REFLECTION/call-sites

**Veredito: accept-partial** (igual ao proposto). Nenhum defeito encontrado.

## Método da revisão

- Recontagem independente de `reflection_apis.jsonl` (91 linhas) e
  `reflection_call_sites.jsonl` (11.078 linhas); verificação cruzada de
  cada site contra `shared/bl_map.jsonl` e de amostras de `.eh_frame`
  contra `shared/eh_frame_ranges.jsonl` (242.878 intervalos).
- Universo conferido: 36.421 métodos Assembly-CSharp em
  `metadata_methods.jsonl` (recontado) e 35.830 extents em
  `t024-reconciliation/method-extents.jsonl` (recontado).

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | APIs de reflexão: 91; com vaddr 72; vaddr nulo 19 (lista em `result.json` tem 19 entradas) | PASS |
| C2 | Call sites: 11.078 | PASS |
| C3 | Todos os 11.078 sites existem em `bl_map.jsonl` para o vaddr da API correspondente | PASS |
| C4 | Chamadores nomeados 3.575 / `.eh_frame` 7.503 (3.575+7.503=11.078) | PASS |
| C5 | Chamadores distintos 1.399 — por mdi/vaddr (recontado: 1.399 mdi distintos; 1.349 nomes distintos — ver observação) | PASS |
| C6 | Chamadores distintos em Assembly-CSharp: 118; sites em Assembly-CSharp: 438 | PASS |
| C7 | Funções `.eh_frame` distintas: 2.404 | PASS |
| C8 | Amostra aleatória de 300/300 sites `.eh_frame` dentro de um intervalo FDE de `eh_frame_ranges.jsonl` | PASS |
| C9 | Soma de `call_sites_by_caller_image` = 11.078 | PASS |
| C10 | Top por API recontado do arquivo: GetTypeFromHandle 10.602, GetMethod 138, CreateInstance 72, MethodBase.Invoke 55, GetConstructor 54, GetProperty 41, GetFields 26, Assembly.Load 19 | PASS |
| C11 | Em Assembly-CSharp: GetMethod 4, MethodBase.Invoke 4, CreateInstance 0, GetType 0, Assembly.Load 0 | PASS |
| C12 | Alvo refletido `unknown` nos 11.078, com motivo exato (análise de strings/argumentos não feita neste filho) | PASS |
| C13 | 19 APIs de vaddr nulo documentadas como gap (indetectáveis por BL) | PASS |
| C14 | `evidence: STATIC`, `game_executed: false`; reflexão explicitamente NÃO descartada | PASS |

## Defeitos

Nenhum.

## Observações (não-defeitos)

- "Distinct callers 1.399" conta métodos por mdi/vaddr, não por nome:
  há 1.349 nomes distintos de chamador — 50 nomes aparecem com >1
  mdi/vaddr (sobrecargas genéricas com o mesmo nome). O número 1.399
  está certo na base mdi; a base de contagem poderia ser explicitada
  em `result.json`.
- `call_sites_by_api_top` soma 11.068, não 11.078: a lista tem 15
  entradas ("top"), faltam 10 sites de APIs menores. É "top", não
  exaustivo — correto, sem defeito.
- A atribuição dos 7.503 sites a funções `.eh_frame` (e não a métodos)
  está verificada por amostra; a identidade dessas 2.404 funções (a qual
  método genérico pertencem) fica corretamente `unknown`.
