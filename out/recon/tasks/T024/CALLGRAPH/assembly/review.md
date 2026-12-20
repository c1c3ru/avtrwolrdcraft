# Revisão independente — T024/CALLGRAPH/assembly

**Veredito: accept-partial** (igual ao proposto) **para o grafo como montado,
mas o `result.json` entregue está obsoleto: RE-MONTAGEM PRESCRITA
(ver D1).** Eu não a executo — só a prescrevo. O grafo em si verifica
integralmente; o que está errado é o registro de quais filhos foram
incorporados.

## Método da revisão

- Recontagem independente de `callgraph_edges.jsonl` (311.706 linhas) e
  `callgraph_indirect_unknown.jsonl` (83.719 linhas); comparação exata de
  conjuntos (site, alvo) contra `shared/bl_map.jsonl` e
  `shared/blr_sites.jsonl`.
- Verificação de subconjunto: arestas de EVENTS (1.281+1.306), sites de
  REFLECTION (11.078), feeders de CLOSURES (123), sites de DELEGATES
  (467+505) e branches de SCENE (5) contra os arquivos do grafo.
- Verificação dos exemplos de sanidade citados (Spine, `add_OnInitAction`,
  BLR HomePlayButton) e do estado atual em disco dos 4 filhos dados como
  ausentes (GENERICS ×2, DELEGATES, SCENE).
- Leitura de `run_callgraph.py`: a "incorporação" dos filhos é por
  referência (lê os `result.json` deles); os arquivos de arestas não
  carregam enriquecimento por filho.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Arestas diretas 311.706 = `bl_map.jsonl` achatado (311.706); conjunto (site, alvo) idêntico | PASS |
| C2 | Chamador nomeado 227.097 / `.eh_frame` 84.609 / unknown 0 | PASS |
| C3 | Alvos distintos 38.917 por vaddr (= linhas de `bl_map.jsonl`; 35.210 nomes distintos — colisões de nome esperadas em genéricos) | PASS |
| C4 | Arestas indiretas 83.719, todas com alvo `unknown` | PASS |
| C5 | Sanidade: 0 arestas para `ListPositionCtrl.add_OnInitAction` (mdi 1338, `0x1fbd120`) — consistente com EVENTS (0 subscribers) | PASS |
| C6 | Sanidade: aresta `Spine.SkeletonInfo.SetSkeltonInfo -> BoneInfo.SetInfo @ 0x205a8b0` presente; `target_mdi: 0` é legítimo (`BoneInfo.SetInfo` é o mdi 0 do índice, vaddr `0x1c51210`) | PASS |
| C7 | Sanidade: BLR `0x2058174` (HomePlayButton) no arquivo indireto com chamador `Game.Home.HomePlayButton.LoadPlayScene` e alvo unknown | PASS |
| C8 | Subconjuntos: EVENTS subscriber 1.281/1.281 e remover 1.306/1.306 no grafo; REFLECTION 11.078/11.078; CLOSURES feeders 123/123 | PASS |
| C9 | Subconjuntos dos filhos dados como ausentes: DELEGATES exact 467/467 e generalized 505/505 BLR no arquivo indireto; SCENE branch sites 5/5 no grafo direto | PASS |
| C10 | VTABLE incorporado com números corretos (16.859 tipos, 221.020 slots, 219.605 resolvidos, 1.415 unknown, `accept`) | PASS |
| C11 | Seção `children` de `result.json`: GENERICS/instantiation-identity, GENERICS/invokers-rgctx, DELEGATES/indirect-call-census e EVENTS/scene-subscribers marcados `on_disk: false` | **FAIL** — ver D1 |
| C12 | `distinct_direct_callers_named: null` | **FAIL** — ver D2 |
| C13 | `evidence: STATIC`, `game_executed: false`; nenhuma ligação por nome (alvos por vaddr exato) | PASS |

## Defeitos

### D1 — MATERIAL: montagem obsoleta — os 4 filhos "ausentes" EXISTEM em disco agora; re-montagem necessária

- **Evidência (estado atual do disco, verificado por mim):**
  - `T024__GENERICS__instantiation-identity/` — `result.json` presente,
    veredito proposto `accept-partial` (9.494 generic insts, 75.923
    generic method functions, 97.827 method specs; 8.211 specs com
    ponteiro unknown). Arquivos: `generic_insts.jsonl` (9.494),
    `generic_method_functions.jsonl` (75.923),
    `method_specs_identity.jsonl` (97.827).
  - `T024__GENERICS__invokers-rgctx/` — `result.json` presente, veredito
    proposto `accept` (16.451 invokers, 15.458 RGCTX, 96 módulos).
  - `T024__DELEGATES__indirect-call-census/` — `result.json` presente,
    veredito proposto `accept` (467 hits exatos verificados por
    disassembly, 505 no scan generalizado).
  - `T024__EVENTS__scene-subscribers/` — `result.json` presente,
    veredito proposto `accept` (5 arestas provadas re-verificadas,
    remoção de `activeSceneChanged` com 5 confirmadas + 1 parcial).
  - O `result.json` da montagem ainda diz `on_disk: false` e
    `verdict_proposed: null` para os 4, e `notes.md` os lista como
    "ausentes em disco ao final desta montagem". Isso era verdade às
    13:21–13:22; deixou de ser verdade (os 4 chegaram entre 13:26 e
    14:09).
- **Consequência:** o residual unknown declarado ("os 4 filhos ausentes")
  está desatualizado, e a montagem não incorpora o que esses filhos
  entregam. O grafo de arestas em si **não** precisa mudar de tamanho
  (C8–C9: tudo o que esses filhos apontam já está nos arquivos — as
  arestas diretas/indiretas cobrem os sites), mas a montagem precisa
  ser re-executada para: (a) atualizar a seção `children` com
  `on_disk: true` + vereditos + contagens dos 4; (b) re-verificar as
  contagens após a incorporação; (c) revisar o residual unknown
  (o que esses filhos resolvem passa a resolvido por referência;
  o que segue unknown — ex. alvos de delegate, que o filho DELEGATES
  registra como runtime-only — permanece unknown documentado).
- **Prescrição explícita — RE-MONTAGEM NECESSÁRIA (não executada por mim):**
  re-rodar `run_callgraph.py` com os 9 filhos presentes em disco e
  re-verificar `result.json` + contagens antes de qualquer envio.
  Enriquecimento recomendado na re-montagem (não obrigatório para o
  veredito): anotar nas 467 linhas do arquivo indireto correspondentes
  ao censo exato de delegates um campo `delegate_idiom: true` com a
  proveniência do filho DELEGATES (hoje essas linhas são indistinguíveis
  das demais 83.252); idem, se viável, anotar os sites de interface
  classificados quando o filho INTERFACES sair de `pending`.

### D2 — `distinct_direct_callers_named` está `null` em `result.json`

- **Evidência:** `result.json` → `counts.distinct_direct_callers_named:
  null`. Valor correto, recontado por mim em `callgraph_edges.jsonl`:
  **65.907** chamadores nomeados distintos (por vaddr; igual por mdi).
  Para referência, chamadores `.eh_frame` distintos: 38.284.
- **Fix-up:** preencher o campo com `65907` na re-montagem (D1).

### D3 — OBSERVAÇÃO (não-defeito): incorporação é só por referência

- **Evidência:** `run_callgraph.py` lê os `result.json` dos filhos
  (linhas 96–151) e os referencia na seção `children`; nenhum dado
  por filho (ex. arestas de subscriber, feeders, classificações de
  delegate) é fundido nos arquivos de arestas. Isso é coerente com o
  fato de que todas essas arestas já são BL/BLR do passo compartilhado
  (C8–C9), mas significa que o "grafo montado" não ganha informação
  nova além do BL+BLR — a informação dos filhos vive nos `result.json`
  referenciados, não no grafo. Para o aceite do pai T024 ("cada call
  site com resolução/proveniência e unknown explícito"), isso basta
  para os sites diretos; para os 83.719 BLR, a resolução depende dos
  filhos INTERFACES (pending) e DELEGATES (alvos runtime-only) — o
  residual declarado em notes.md está correto nesse ponto.
- **Atenção ao GENERICS na re-montagem:** o filho de identidade genérica
  deixa 8.211 specs com ponteiro unknown e registra que o mesmo endereço
  pode representar vários contratos genéricos. O grafo direto usa vaddr
  exato (correto), mas qualquer leitura do grafo por nome de método
  precisa carregar esse caveat — ele está em notes.md do CALLGRAPH e
  deve ser preservado na re-montagem.

## Observações (não-defeitos)

- Tamanhos citados (133 MB / 33 MB) são artefatos locais de trabalho;
  a decisão de envio é do coordenador (mesmo motivo da exclusão dos
  .jsonl na Onda B do T021).
- O veredito `accept-partial` do grafo como montado se mantém: as arestas
  diretas/indiretas estão corretas e completas em relação ao passo
  compartilhado de desassembly (`stats.json`: 10.091.277 instruções,
  `bl_raw` 1.244.738, `bl_edges_known_method` 311.706 — conferem).
