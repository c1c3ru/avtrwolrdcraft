# T024/CALLGRAPH/assembly — notas

- **Método:** montagem a partir dos censos em disco ao final da Onda A. Arestas diretas
  = `BL`/`B` tail-call para vaddr conhecido de método (`shared/bl_map.jsonl`,
  311.706 arestas, 38.917 alvos distintos), com chamador atribuído por bisect sobre
  inícios de método e, em falta, por intervalo FDE do `.eh_frame`
  (`shared/eh_frame_ranges.jsonl`, 242.878 intervalos). Alvo resolvido por
  `metadata_methods.jsonl` (vaddr exato — nenhuma ligação por nome).
- **Resultados:** 311.706 arestas diretas — 227.097 com chamador nomeado, 84.609 com
  chamador função `.eh_frame` sem método nos metadados, **0 com chamador unknown**.
  Chamadores nomeados distintos: **65.907** (por vaddr; igual por mdi — recontado na
  re-montagem e confirmado pela revisão independente, D2). 83.719 arestas indiretas
  (`BLR`) entram em `callgraph_indirect_unknown.jsonl` com alvo `unknown` (o alvo de
  um `BLR` não é resolvível estaticamente a partir do `BLR` isolado).
- **RE-MONTAGEM (fix-up CALLGRAPH-D1, 19/12/2026 ~19:35 -03):** a primeira montagem
  (13:21–13:22) marcou 4 filhos do grupo B como ausentes em disco; os 4 chegaram
  entre 13:26 e 14:09. A revisão independente adjudicou D1 (material) e prescreveu
  a re-montagem; `run_callgraph.py` foi re-rodado com os 9 filhos presentes em disco.
  O grafo direto **não mudou de tamanho nem de conteúdo** (311.706 arestas,
  byte-idêntico ao anterior, SHA e09c13d5…); o arquivo indireto ganhou apenas a
  anotação dos 467 sites do censo exato de delegates (ver abaixo).
- **FIX-UP CALLGRAPH-D1b, 19/12/2026 ~22:40 -03 (condição da re-revisão):** a
  re-revisão encontrou a cópia de CLOSURES obsoleta por corrida de 3 s com o
  fix-up paralelo CLOSURES-D1 (result.json dele 22:35:20 UTC, 3 s depois desta
  montagem 22:35:17). Corrigido o literal "8.211" → "8.454" na string de `notes`
  de `run_callgraph.py` e re-executado o script: absorveu o CLOSURES vivo
  (1.100 real + 39 unknown) e o texto de `notes.md` foi ajustado junto. O grafo
  não mudou (arestas diretas byte-idênticas, SHA e09c13d5…; indireto
  byte-idêntico, SHA 891d5d5d…). Detalhe em
  `fixups/CALLGRAPH-D1b/fixup-report.md`.
- **Filhos incorporados (lidos do disco, todos `on_disk: true`):**
  - `T024/VTABLE/census` (grupo A): `accept` — 16.859 tipos, 221.020 slots, 219.605
    resolvidos, 1.415 unknown. O censo apareceu em disco durante esta Onda A.
  - `T024/EVENTS/declarations`: `accept-partial` — 458 eventos, 1.281 arestas de
    subscriber, 1.306 de remover.
  - `T024/CLOSURES/candidates`: `accept-partial` — 1.100 real closures (+ 39 unknown
    por lista de métodos vazia), 123 arestas de feeder.
  - `T024/REFLECTION/call-sites`: `accept-partial` — 11.078 call sites, alvo unknown.
  - `T024/INTERFACES/dispatch`: `pending` — 83.719 BLR inventariados; caso
    HomePlayButton com causa do unknown verificada localmente (GOT → bloco não-token).
  - `T024/GENERICS/instantiation-identity`: `accept-partial` — 9.494 generic insts,
    75.923 generic method functions, 97.827 method specs; **8.454 specs com ponteiro
    unknown, dos quais 243 null-pointer** (o filho foi re-rodado pelo seu próprio
    fix-up em 19/12 22:35 UTC; na revisão D1 o número era 8.211 — a diferença de
    +243 é a decomposição null-pointer, não um erro desta montagem; os `counts`
    foram copiados verbatim do `result.json` dele).
  - `T024/GENERICS/invokers-rgctx`: `accept` — 16.451 invokers, 15.458 RGCTX,
    96 módulos.
  - `T024/DELEGATES/indirect-call-census`: `accept` — 467 hits exatos verificados
    por disassembly, 505 no scan generalizado.
  - `T024/EVENTS/scene-subscribers`: `accept` — 5 arestas provadas re-verificadas,
    remoção de `activeSceneChanged` com 5 confirmadas + 1 parcial.
- **Enriquecimento (recomendado pela revisão, D1):** as 467 linhas do arquivo
  indireto correspondentes ao censo exato de delegates levam
  `delegate_idiom: true` + `delegate_provenance:
  "T024/DELEGATES/indirect-call-census (exact scan, 467 hits)"`. A junção usou o
  campo `blr` do censo (endereço da instrução BLR), verificado 467/467 presente
  em `blr_sites.jsonl` e no arquivo indireto antes da re-montagem. Os alvos
  continuam `unknown` (runtime-only, segundo o filho DELEGATES).
- **Caveat GENERICS (D3, preservado):** o filho de identidade genérica deixa 8.454
  specs com ponteiro unknown e registra que o mesmo endereço pode representar
  vários contratos genéricos. O grafo direto usa vaddr exato (correto), mas
  qualquer leitura do grafo por nome de método precisa carregar esse caveat.
- **Verificação de sanidade:** nenhuma aresta para `ListPositionCtrl.add_OnInitAction`
  (mdi 1338) — consistente com o filho de eventos (0 subscribers estáticos);
  exemplo conferido: `Spine.SkeletonInfo.SetSkeltonInfo -> BoneInfo.SetInfo @ 0x205a8b0`;
  o BLR `0x2058174` (HomePlayButton) está no arquivo indireto com chamador
  `Game.Home.HomePlayButton.LoadPlayScene` e alvo unknown. Re-verificado após a
  re-montagem: conjunto (site, alvo) do grafo direto idêntico ao `bl_map.jsonl`
  achatado (311.706); alvos distintos 38.917; indireto 83.719, todos unknown,
  sites idênticos a `blr_sites.jsonl`.
- **Tamanhos (para decisão de envio):** `callgraph_edges.jsonl` 133.258.054 B
  (inalterado), `callgraph_indirect_unknown.jsonl` 33.473.547 B (+50.903 B pelas
  467 anotações de delegate). São artefatos locais de trabalho; o que vai
  ao repo é decisão do coordenador (a Onda B do T021 excluiu .jsonl de 25,9/29,2 MB do
  envio pelo mesmo motivo).
- **Residual unknown que bloqueia o aceite do pai T024:** alvos dos 83.719 BLR
  (467 deles com idiom de delegate anotado, alvos runtime-only); alvos refletidos
  dos 11.078 sites; 90 eventos sem subscriber estático; 1.068 closures
  sem feeder estático; 1.415 slots de vtable unknown; 8.454 specs genéricos com
  ponteiro unknown; ordem de invocação; efeitos (runtime ausente); dependências
  T022/T023. Nenhum filho ausente em disco (`children_absent_from_disk: []`).
- **Veredito proposto:** `accept-partial`.
