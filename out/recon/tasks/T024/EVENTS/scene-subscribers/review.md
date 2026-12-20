# Revisão independente — T024/EVENTS/scene-subscribers

**Veredito: accept-partial** (trabalhador propôs accept).
Revisor independente; arquivos do trabalhador só lidos; nada escrito no GitHub.

## Método da revisão

Branches re-disassemblados com capstone próprio (alvos resolvidos via operando
imediato); cada `handler_ref` re-derivada da cadeia GOT → usage → token → mdi
com leitura RELA-aware (`review/check_c5.py`, `ev_c5.json`); métodos `add_*` /
`remove_*` resolvidos em `metadata_methods.jsonl`; `.ctor` UnityAction conferido
no filho 2 (spec 65694).

## Checks

| Check | Resultado |
|---|---|
| Linhas: 26 (5 arestas + 9 candidatos + 4 remoções Stage + 6 remoções activeSceneChanged + 2 sinais de ordem) | PASS |
| Arestas provadas: 5/5 branches → add_*; 5/5 handler refs (índice + nome + usage) | PASS |
| Candidatos: 9/9 branches → add_*; 9/9 likely_handler == última ref re-derivada | PASS |
| Remoções Stage: 4/4 branches → remove_*; 4/4 handlers | PASS |
| Remoção activeSceneChanged: 6/6 branches → 0x3cdc120 + BL para .ctor 0x305a558; 5/5 handlers | PASS |
| UnityAction`2..ctor 0x305a558 = spec 65694, class_inst [Scene, Scene] | PASS |
| DefaultExecutionOrder: typedef 11670 existe; tabelas localizadas (@16009380/16042776/16064384) | PASS |
| Ordem de invocação dos 2 assinantes do Stage2 | **FAIL — D1** |

Totais de assinantes conferem: Stage1 1+7=8, Stage2 2+1=3, Stage3 1+1=2,
activeSceneChanged 1.

## Defeitos

**D1 (acceptance incompleto) — ordem de invocação do Stage2 não determinada.**
O acceptance pede explicitamente: *"determine invocation order where an event has
several subscribers (Stage2 has 2)"*. O trabalhador registra a ordem como unknown
por construção (Awake em runtime) e `DefaultExecutionOrder` como NOT CHECKED.
Mas o atributo `DefaultExecutionOrder` é justamente o mecanismo estático que pode
determinar a ordem de Awake — sem decodificá-lo (ou estabelecer que nenhuma das
duas classes o carrega), o item fica em aberto.

**Fix-up:** decodificar os atributos `DefaultExecutionOrder` de
`PWC.PersistentData.PersistentDataManager` e `PWC.Level.LevelManager` (typedef 11670;
`attributesInfo` @16009380, `attributeTypes` @16042776, `attributeTypesRange`
@16064384) e registrar a ordem; ou estabelecer que nenhuma das duas o carrega —
o que fecha o item como "sem sinal estático; ordem é Unity-default/runtime-only".
Atualizar as 2 linhas `stage2_order_signal` e `result.json`.

**D2 (menor) — handler da remoção 0x1d6fb00 não recuperado.**
Site confirmado (branch → 0x3cdc120 + BL para o .ctor 0x305a558 verificados), mas
`likely_handler` null e `handler_refs` []. O rastreador não cobre carga por
`mov x2, xN` ou carga de campo.

**Fix-up:** estender o rastreador (mov/carga de campo) ou resolver o handler de
0x1d6fb00 por disassembly manual; atualizar a linha para `confirmed` (ou manter
`confirmed-partial` com o unknown nomeado).

## Observações

- O1: nas remoções do LevelManager, o handler é o da última ref antes do branch
  (regra aplicada consistentemente).
- O2: `SafeAction`1.op_Addition` (spec 93904) corretamente excluído como handler
  no site 0x1e64304.

## Pendente para accept

D1 (ordem Stage2) e D2 (handler de 0x1d6fb00).
