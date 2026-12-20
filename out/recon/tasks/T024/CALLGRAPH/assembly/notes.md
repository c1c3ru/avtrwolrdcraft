# T024/CALLGRAPH/assembly — Onda B — notes.md (FIX-UP D1–D4)

Veredito proposto: **accept-partial**. Nada escrito no GitHub. Base: Onda A D1b
(result.json SHA `47f23e14…`, grafo direto 311.706 arestas, indireto 83.719).

**Fix-up aplicado (esta revisão do arquivo):** re-montagem contra os artefatos
vigentes — INTERFACES corrida 6 (fix-ups D-B1–D-B5), CLOSURES, EVENTS
(declarations D1 + scene-subscribers R1) e REFLECTION (D1, só prosa).
Script: `scripts/remount_callgraph_fixup.py`; relatório:
`scripts/remount_report.json`; diffs e verificação em `fixup.md`. Nada em
`work/` foi tocado; os originais seguem em
`work/T024__CALLGRAPH__assembly/`.

## 1. O que mudou nesta onda

- **Grafo direto: 311.706 → 418.467 arestas** (+106.761), com
  `callgraph_edges_generic_instantiations.jsonl` (SHA `9f378c2ce48d9e11…`,
  **byte-idêntico ao original** — re-gerado na re-montagem e conferido por
  SHA). Chamadores: 97.592 em método nomeado, 9.169 em função eh_frame,
  0 unknown. Nenhum ponteiro genérico é compartilhado por mais de 1 spec
  (0 linhas com `target_shared_by_spec_count > 1`).
- **Distintos do grafo aumentado (D2, re-derivados): 68.324 alvos** (38.917
  bl_map ∪ 29.407 genéricos, interseção 0) e **69.468 chamadores nomeados
  por mdi** (65.907 Onda A ∪ 16.330 genéricos, 3.561 novos). A re-derivação
  da parte Onda A reproduz exatamente os 65.907 registrados, o que valida
  o método de atribuição.
- **BLR: 83.719 sites classificados 1 a 1** em
  `callgraph_indirect_resolution.jsonl` (SHA `db7f23de756f9f07…`), cada linha
  com a categoria própria e a classe/junção do irmão T024/INTERFACES/dispatch
  **corrida 6** (0 divergências na comparação total).
- **Resíduos quantificados por categoria** (seções 3–7). Nenhum alvo BLR foi
  resolvido por ponteiro de dados ou por `adr`.

## 2. Método

### 2.1 Varredura BL/B → instanciações genéricas

Varredura vetorizada (numpy) das seções executáveis por `bl` (0x94000000) e
`b` (0x14000000). Validação do método: recuperou **311.706/311.706** pares
(site,alvo) de `bl_map.jsonl`, 0 novos pares com alvo em método, 0 perdidos —
taxa de falso positivo ~0. Encontrou **106.761 sites BL/B almejando
ponteiros de instanciação genérica** (29.407 alvos distintos, todos
executáveis); 0/75.682 ponteiros genéricos estavam em `bl_map` ou em
`method_starts`. Outros 1.099.456 pares BL/B têm alvo nem em método nem em
genérico (helpers de runtime etc.) — fora do escopo do grafo direto.
Chamador atribuído como em `run_callgraph.py` (bisect em `method_starts` +
fallback eh_frame). Alvo = spec da instanciação, com
`target_method_definition_index` e args de instanciação copiados verbatim
de `method_specs_identity.jsonl`.

### 2.2 Classificação BLR (passo 1)

Para cada um dos 83.719 sites, rastreio para trás (máx. 48 instruções, dentro
da função; funções agrupadas, disassembly descartado após uso — a primeira
tentativa morreu por OOM com cache ilimitado). Função = `caller_vaddr`
(nomeado) ou início eh_frame; disassembly linear a partir do início (seguro
em AArch64: instruções de 4 bytes). Correções no tracer: `regs_write` do
capstone só lista registradores implícitos — usar
`operands[].access & CS_AC_WRITE`; normalizar w-regs para x-regs (escrita
w8 define x8); chamada destrói caller-saved x0–x7, x9–x15; parar em `ret`;
`bl`/`blr` define x0 (retorno) — checar antes do hit.

**Bug do `adrp` (corrigido, re-execução concluída):** o `imm` do capstone
para `adr`/`adrp` já é o endereço absoluto — o código somava a página do PC,
gerando endereços fora dos segmentos (ex.: 0x602f500). Confirmado por
decodificação manual (adrp @0x1b363b4: word 0xf0014e08, página 0x44f9000,
seção .data; adr @0x1c51810: imm 0x1c51820, absoluto). A correção não mudou
as categorias, só os valores de `data_addr` (ex.: 0x44f9500). A versão com
bug foi preservada em `scripts/blr_classification_pass1_buggy_adrp.json`.

### 2.3 Checagem do helper de runtime (finalização)

Checagem mecânica da presença do `bl #0x1b7ba44` (helper de runtime de
dispatch de interface) na janela de 12 instruções antes do site, por
varredura de bytes, sem disassembly (`scripts/finalize_blr.py`). Resultado:
13.477/14.889 `pair_load_delegate_like` têm o `bl` do helper; 1.412 não.

### 2.4 Junção com os irmãos da Onda B (vigentes após os fix-ups)

- **INTERFACES/dispatch** (`fixups/INTERFACES/blr_classification.jsonl`,
  corrida 6, 83.719 linhas): junção por site; campos
  `sibling_interfaces_class`, `sibling_interfaces_join`,
  `sibling_interfaces_join_key`,
  `sibling_interfaces_implementation_count` copiados para cada linha da
  resolução. O campo `implementations` foi **removido** de todas as linhas
  pelo fix-up do irmão (0 ocorrências) — a junção real está em
  `join`/`join_key`/`implementation_count`; os conjuntos estão em
  `fixups/INTERFACES/interface_join_sets.jsonl` (1.160 sets). Verificação
  total neste fix-up: cada linha joined bate com o seu conjunto
  (`join_key`, `implementation_count`, nome da interface) — **0
  divergências**.
- **REFLECTION/call-sites** (`reflection_call_sites.jsonl`, 11.078 linhas):
  cross-tab por site com a reclassificação própria (seção 4). Versão vigente:
  **1 resolved + 139 partial + 10.938 unknown**. O fix-up D1 do irmão foi
  só documentação (tabela de famílias em `notes.md`): non_token 6.031,
  field_load 3.142, load_from_unk 1.318, total 1.335; 6.023 é a contagem do
  crosscheck do CLOSURES, não a contagem final de motivos.
- **CLOSURES/candidates** (`closures_resolved.jsonl`, 1.147 linhas):
  1.100 com feeder estático, **47 sem feeder** (seção 6).
- **EVENTS/declarations** (`events_resolved.jsonl` corrigido, fix-up D1):
  effects 345 resolved / 6 partial / 2 resolved_virtual / 1
  virtual_no_override / 104 unknown; os 99 eventos sem subscriber do
  CALLGRAPH seguem `unknown` lá; a aresta do evento 267 (site 0x1e5cbf4)
  aponta agora para mdi 12811 (`b__0`, `handler.site 0x1e5cb48`,
  `ctor_site 0x1e5cb58`), `likely`, via `array_roundtrip`; o evento segue
  `partial`; nenhuma contagem mudou.
- **EVENTS/scene-subscribers**: remove activeSceneChanged **6/0**
  (confirmado, 0 partial) — a cópia Onda A em `result.json` dizia 5/1.

## 3. BLR — categorias finais (83.719)

| categoria | n | motivo do alvo unknown |
|---|---:|---|
| field_load_pending | 33.005 | `ldr xK,[base,#off]` de campo de objeto; base é `this`/argumento/campo — junção por slot não derivável (seção 3.1) |
| incoming_argument | 13.867 | registrador vem do argumento de entrada da função (amostra 30/30; última escrita `mov xN,x0`, mediana 3 instruções, 0 chamadas entre em 26/30) — genuinamente interprocedural |
| helper_pair_load | 13.477 | par (method_ptr,target) após `bl` ao helper 0x1b7ba44 — dispatch de interface em runtime |
| vtable_pair_load | 10.242 | `ldp (method_ptr,x1)` do struct klass `[base,#0x168..0x1c8]` (VirtualInvokeData, stride 16); junção por slot pendente do irmão INTERFACES |
| pair_load_other_data | 10.195 | pares de dados (`ldp x8,x2` / `x8,x3` e outros offsets) — não é par (method_ptr,target) |
| pair_load_no_helper_in_window | 1.412 | par (method_ptr,target) sem `bl` ao helper na janela de 12 instruções — alvo runtime-only |
| call_result | 883 | registrador é retorno de chamada (ex.: `bl #0x1b886ac`) |
| delegate_exact | 467 | idioma exato de delegate (anotado; alvo runtime-only) |
| data_load_not_a_method | 115 | 93 ponteiros de helpers de runtime (ex.: 0x1b41dcc, 72 sites), 19 .bss ilegível, 3 null — nenhum resolvível |
| delegate_generalized | 38 | idioma generalizado de delegate (anotado, proveniência mais fraca) |
| stack_spill | 15 | registrador restaurado da pilha |
| computed_or_other | 2 | 0x1bd0114 (`cmp x8,#2`), 0x2e0d470 (`ldrb w8,[x0,#0x135]`) |
| disasm_desync | 1 | 0x1921558: a palavra é 0xd63f0120 = `blr x9` válido; o disassembly linear dessincronizou (dado embutido) — artefato do classificador; o irmão INTERFACES classifica o mesmo site como delegate (load em 0x1921534) |

Soma: 33.005+13.867+13.477+10.242+10.195+1.412+883+467+115+38+15+2+1
= **83.719** ✓. Resolvidos por ponteiro de dados/adr: **0**.

### 3.1 Junção de slot de vtable — resultado negativo

- Candidatos klass-chain (base de `ldr xK,[x0,#0]`): 6.999; com caller
  nomeado 5.079; 4.074 declarantes resolvidos (incl. GENERICINST via
  Il2CppGenericClass). **Interseção de bases vazia** — nenhuma base cobre
  >769/2.487 (31%); top 0x208 (769), 0x200 (754), 0x238 (723); 87 bases
  cobrem ≥100, 0 cobre ≥1.000 — distribuição plana, consistente com o nulo.
  Split static/instance dos klass-chain: instance 4.467 (1.508 virtual +
  2.959 não-virtual), static 612 — receptor `this` vale em 88%, não explica
  a falha. (O campo `vtable_base_intersection: [0,8]` do passo 1 era da
  população errada — this_field_load direto, com só 11/175 declarantes
  resolvidos — e está superseded; o valor vigente é vazio, passo 2a.)
- Conclusão: a junção por slot por site **não é derivável nesta onda**;
  fica com o irmão INTERFACES/dispatch, com o inventário classificado como
  handoff (`scripts/blr_pass2a_vtable_join.json`: 5.079 candidatos, 4.074
  declarantes, interseção `[]`, 0 joined).

### 3.2 Junção do irmão INTERFACES (por site) — corrida 6

- Sites interface: 19.700; **joined 13.423** (1.160 join sets distintos;
  51.060 implementações listadas). Não joined: 4.390 `no_interface_got` +
  1.789 `no_join` + 98 `joined_empty` = 6.277.
- Dos 13.423 joined: **1.195 com implementação única** (alvo singleton
  resolvido) e **12.228 em conjunto candidato** de tamanho 2–1.505.
  Estatísticas separadas por população (D3 — não misturar): **candidatos:
  mediana 604, média 532,8, mín. 2, máx. 1.505; 7.685 >100**; joined
  (incl. singletons): mediana 604, média 485,4, mín. 1, máx. 1.505. Definição (D3): mediana 604 e média 532,8 são por site joined (n=12.228 sites em conjunto candidato de tamanho ≥2), não por conjunto distinto — por conjunto distinto (n=1.160 join sets) a distribuição de tamanhos daria mediana 7 e média 71,8.
  O "join" é, portanto, na maioria um conjunto candidato — não uma
  resolução a um único alvo.
- Balanço BLR com a junção: singleton resolvido **1.195**; em conjunto
  candidato **12.228**; sem conjunto **70.296** (83.719 − 13.423).
- Variação corrida 5 → corrida 6 (fix-ups D-B1/D-B2 do irmão): joined
  13.361 → 13.423 (+62, não ~173 — 191 dos 253 novos sites caem em
  `no_interface_got`: valor de retorno de helper de runtime, não de GOT
  slot); conjuntos 1.119 → 1.160; implementações 50.390 → 51.060.
- Cross-tab (categoria própria × classe do irmão) — corroboração mútua:
  `helper_pair_load` → interface 13.477/13.477 (100%);
  `vtable_pair_load` → virtual 10.150/10.242 (99,1%);
  `delegate_exact`+`delegate_generalized` → delegate 505/505 (100%);
  `incoming_argument` → other 13.867/13.867; `field_load_pending` →
  virtual 17.481 / other 9.975 / delegate 5.296 / interface 253 (os 253
  novos sites D-B1 caem todos aqui — `ldr` disp==0 de campo).

## 4. Reflexão (11.078 sites)

Reclassificação própria (`scripts/reflection_reclassification.jsonl`):

- **10.931 não-arestas**: GetTypeFromHandle 10.602 + APIs de consulta de
  metadados 299 + Assembly.Load 19 + FieldInfo.SetValue 11.
- **147 invocadores com alvo unknown**: MethodBase.Invoke 55,
  ConstructorInfo.Invoke 12, PropertyInfo.GetValue 7, PropertyInfo.SetValue
  1, Activator.CreateInstance 72. Junção CreateInstance: os 72 são overloads
  não-genéricos (60 BL + 12 B tail-call) com argumento System.Type em
  runtime → **0** resoluções via CreateInstance<T>.

Reconciliação com o irmão REFLECTION (versão vigente, 1 resolved + 139
partial + 10.938 unknown):

| própria \ irmão | unknown | partial | resolved |
|---|---:|---:|---:|
| non_call_no_edge (10.931) | 10.798 | 132 | 1 |
| invoking_target_unknown (147) | 140 | 7 | 0 |

- Dos 147 invocadores: 7 partial (6 MethodBase.Invoke + 1
  PropertyInfo.GetValue), **140 unknown restantes**, 0 resolved.
- Dos 10.931 não-arestas: o irmão identificou estaticamente o membro
  consultado em 133 (95 GetMethod + 24 GetProperty + 13 GetField + 1
  Assembly.Load) — identificação do membro, não aresta de chamada.
- Soma: 10.931 + 147 = 11.078 ✓.

## 5. Slots vtable (1.415, raw 0x1)

**Todos em classes abstratas** (flags 0x80, sem 0x20 interface), 408 tipos
distintos → vazios por construção; restante como dado faltante: **0**.
(`scripts/vtable_slots_classification.jsonl`.)

## 6. Closures (1.147)

- 79 já tinham feeder estático (Onda A).
- **7 feeders resolvidos via vaddr de instanciação genérica** (nomes
  genéricos, ex.: `<>c__DisplayClass5_0`1`, `PWC.SafeAction`1`,
  `PWC.UIItemPool`1`). Só 6 nomes de closure contêm backtick.
- Irmão T024/CLOSURES/candidates (vigente): **1.100 com feeder
  estático, 47 sem feeder** (39 field-only, sem métodos, + 8 não-reais).
  Combinando as duas definições de feeder (BL + referência estática),
  restam **40 sem feeder de nenhum tipo**: os 39 field-only + tdi 3886
  (`<>c`, o caso `ctor_null_vaddr`). Os 7 com feeder BL genérico estão
  entre os 8 não-reais do irmão — sem contradição, porque são definições
  diferentes: o BL atinge a instanciação compartilhada do `.ctor`, que é
  função nativa real (ver R2 da revisão).
- **D4 — site/alvo de cada feeder** (derivado mecanicamente de
  `method_specs_identity.jsonl` + `bl_to_generic_instantiations.jsonl`;
  cada par é uma aresta do grafo re-montado):

| closure (tdi) | feeder_site | feeder_target | spec |
|---|---|---:|---:|
| `<>c__DisplayClass5_0`1` (1258) | 0x2562dc4 | 0x2714b08 | 833 |
| `<>c__DisplayClass80_0`1` (1386) | 0x24e89a0 | 0x27175b4 | 1071 |
| `<>c__DisplayClass6_0` (3871) | 0x2f8dd3c | 0x2715380 | 871 |
| `<>c__DisplayClass1_0` (3887) | 0x3057d60 | 0x2710b74 | 632 |
| `<>c__DisplayClass31_0`1` (5011) | 0x25cb178 | 0x2712668 | 703 |
| `<>c__DisplayClass51_0`1` (5015) | 0x25cb3dc | 0x271475c | 815 |
| `<>c__DisplayClass17_0`1` (5060) | 0x25cc048 | 0x2710674 | 603 |

  Cada alvo é o `.ctor` da closure (método `<>c__DisplayClass…​..ctor`).
  Os campos `feeder_site` / `feeder_target` / `feeder_target_method` /
  `feeder_target_spec_index` foram incluídos nas 7 linhas de
  `closures_classification.jsonl`; as outras 1.061 linhas estão intactas.
  (`scripts/closures_classification.jsonl` neste diretório.)

## 7. Eventos (99 sem subscriber estático)

- 90 sem subscriber + 9 add null = 99. **0 resolvidos** via instanciação:
  90 sem BL para o `add` em lugar nenhum; 9 `add_null_vaddr`.
- Irmão T024/EVENTS/declarations (vigente, com fix-up D1): os 99 seguem
  `unknown` lá; o irmão resolveu effects de **345/458** eventos (6 partial,
  2 resolved_virtual, 1 virtual_no_override, 104 unknown). A aresta do
  evento 267 foi corrigida (handler mdi 12811, `b__0`, `likely`); o evento
  segue `partial`; nenhuma contagem mudou. (`scripts/events_classification.jsonl`.)

## 8. Specs genéricos (8.454)

| categoria | n | motivo |
|---|---:|---|
| instanciação aberta (args VAR#/MVAR#) | 7.021 | sem função nativa por construção |
| null-pointer com dispatch via invoker | 241 | ponteiro executável; invoker_index→pointer único, 8.264 distintos, 0 conflitos, 0 ponteiros de invoker em method_starts |
| null-pointer sem linha de invoker | 2 | **genuinamente sem explicação restante** |
| sem registro + nunca BL-alvejados | 1.190 | via vaddr da definição |

Soma: 7.021+241+2+1.190 = **8.454** ✓. Explicados: 8.452; restantes: **2**.
Irmão T024/GENERICS/instantiation-identity (Onda B) **não entregou** nesta
onda. (`scripts/generic_specs_classification.jsonl`.)

## 9. Dependências — irmãos da Onda B (vigentes)

- **Entregues e incorporados**: T024/INTERFACES/dispatch (corrida 6),
  T024/REFLECTION/call-sites, T024/CLOSURES/candidates,
  T024/EVENTS/declarations (com fix-up D1), T024/EVENTS/scene-subscribers.
- **Não entregues**: T024/GENERICS/instantiation-identity,
  T024/GENERICS/invokers-rgctx, T024/DELEGATES/indirect-call-census.
  Nada dependeu deles; os resíduos correspondentes estão registrados nas
  seções 6–8.
- O segundo filho desta tarefa (T024/VTABLE/census-residue) foi entregue
  separadamente em `../T024__VTABLE__census-residue/` (veredito accept;
  deriva de `type_full_name` corrigida por re-derivação mecânica, 53.158
  linhas, contagens intactas).

## 10. Verificação (fix-up)

- Filhos da Onda A re-verificados verbatim (counts + veredito + on_disk):
  9/9 OK.
- Somas: BLR 83.719 ✓; direto 311.706+106.761=418.467 ✓; reflexão
  10.931+147=11.078 ✓; closures 1.021+39+1+7+79=1.147 ✓; generics
  7.021+241+2+1.190=8.454 ✓; slots 1.415 explicados, 0 restantes ✓;
  interface 13.423+4.390+1.789+98=19.700 ✓; BLR
  1.195+12.228+70.296=83.719 ✓.
- Varredura BL validada 311.706/311.706 pares de bl_map ✓.
- `callgraph_indirect_resolution.jsonl`: 83.719 linhas; comparação total
  dos 5 campos do irmão contra a corrida 6: **0 divergências**. Antes do
  fix-up, o arquivo antigo divergia da corrida 6 em 1.067 (classe), 1.108
  (join) e 540 (implementation_count) linhas. Campos próprios intactos
  (0 divergências vs. o original).
- Junção INTERFACES: cada linha joined bate com o seu conjunto em
  `interface_join_sets.jsonl` (`join_key`, `implementation_count`,
  interface): **0 divergências**; 1.160 conjuntos; 51.060 implementações;
  campo `implementations` ausente das 83.719 linhas do irmão.
- `callgraph_edges_generic_instantiations.jsonl`: re-gerado byte-idêntico
  (SHA `9f378c2ce48d9e11…`).
- D2: alvos 38.917 ∪ 29.407, interseção 0 → 68.324; chamadores Onda A
  re-derivados 65.907 (valor registrado, valida o método) ∪ 16.330
  genéricos (3.561 novos) → 69.468.
- D4: 7/7 feeders com exatamente 1 BL cada para o `.ctor` genérico
  compartilhado; os 7 pares (site, alvo) são arestas do grafo re-montado.
- Closures: 47 sem feeder (irmão) − 7 com feeder BL = 40; decomposição
  verificada: 39 field-only + tdi 3886.
- EVENTS 267: handler mdi 12811 verificado no arquivo aplicado
  (`subscriber_handlers.jsonl` do fix-up); effects 345/6/2/1/104 idênticos
  work × fix-up; só a linha do evento 267 difere entre os dois arquivos.
- SHAs: arestas genéricas `9f378c2ce48d9e11…`; resolução BLR
  `db7f23de756f9f07…`.

## 11. Resíduos para o coordenador / revisão independente

1. BLR sem conjunto candidato: **70.296** (incl. 33.005 field_load e 13.867
   incoming_argument, ambos interprocedurais por natureza).
2. Junção por slot de vtable/virtual: não derivável nesta onda (seção 3.1);
   o irmão INTERFACES joined só sites de interface.
3. Reflexão invocadora: **140** sites unknown (7 partial do irmão).
4. Closures sem feeder de nenhum tipo: **40** (39 field-only + tdi 3886);
   sem feeder estático (definição do irmão): 47.
5. Eventos sem subscriber: **99** (irmão resolveu effects de 345/458).
6. Specs genéricos: **2** sem invoker.
7. Campo `implementations` do artefato do irmão INTERFACES está removido
   na corrida 6 (0 ocorrências); a junção está em
   `join`/`join_key`/`implementation_count`.
8. Invocação (ordem), efeitos de runtime e deps T022/T023 seguem fora de
   escopo, como na Onda A.
