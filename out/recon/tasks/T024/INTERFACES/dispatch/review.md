# Revisão independente — T024/INTERFACES/dispatch, Onda B

**Veredito adjudicado: accept-partial — SUSTENTADO** (o veredito proposto pelo
autor). O join por site foi executado e está correto onde foi entregue:
13.361/19.447 sites de interface com conjuntos de implementações verificados
por re-derivação independente; o resíduo de 6.086 sites está contabilizado
com exatidão e cada causa foi conferida por amostragem. A revisão encontrou
dois hiatos sistemáticos de classificação (D-B1, D-B2: 260 sites, 0,31% do
inventário) que reduzem a cobertura, mas não invalidam nada do que foi
entregue — por isso o veredito permanece accept-partial e não sobe para
accept. D1 da Onda A está corrigido; D2 está corrigido apenas no resíduo
(D-B3). O campo `implementations` está obsoleto em todas as linhas
(D-B4, ressalva do irmão CALLGRAPH confirmada); o join real está em
`join`/`join_key`/`implementation_count`, verificado consistente.

## Método da revisão

- Recontagem independente dos dois `.jsonl` (83.719 linhas; 1.119 conjuntos)
  e de todas as somas do `result.json`/`notes.md`.
- Re-classificação própria, do zero (script meu, `rev_check.py`, sem importar
  nada de `run_onda_b.py`): amostra estratificada de 260 BLR e, depois,
  **re-derivação integral dos 83.719 sites** com classificador próprio
  (capstone 5.0.7, `.venv-capstone`), comparada linha a linha com o
  trabalhador. Cada divergência foi adjudicada por desassembly.
- Re-execução independente do join em 30 sites joined (resolução
  GOT → `.rela.dyn` → qword → token/ponteiro → `interface_offsets.jsonl` +
  `vtable_slots.jsonl`, com código próprio) + checagem de consistência de
  **todas** as 13.361 linhas joined contra `interface_join_sets.jsonl`.
- Verificação por bytes dos 6 casos citados à mão (0x1ad72d4, 0x1cb969c,
  0x1cb9dc8, 0x1c638b8, 0x20bb5e4, 0x2058174) e dos resíduos (não-token,
  tag inesperada, method_index fora do intervalo, method_index em
  registrador, b.eq partilhado, slow-path helper divergente).
- Verificação dos gates: palavra em cada site citado é BLR real;
  file_offset re-derivado por segmento (LOAD .text delta 0x4000,
  .data delta 0x8000 — `Elf.offset` por segmento, não delta fixo);
  SHAs dos insumos conferidos (`libil2cpp.so` b63661fa…, match True);
  números do censo recontados do arquivo.

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Inventário: 83.719 linhas; classes virtual 30.639 / delegate 5.795 / other 27.838 / interface 19.447 | PASS (somas exatas; ver D-B1/D-B2 para 260 sites) |
| C2 | `by_other_kind` soma 27.838 e confere com `result.json` | PASS |
| C3 | Join: joined 13.361, no_interface_got 4.199, no_join 1.789, joined_empty 98; soma 19.447 | PASS |
| C4 | Resíduo 6.086 = 4.199 + 1.775 (não-token) + 98 + 6 (tag) + 8 (M fora do intervalo) | PASS |
| C5 | `interface_join_sets.jsonl`: 1.119 linhas, 50.390 implementações | PASS |
| C6 | Consistência join: as 13.361 linhas joined batem com os join sets (join_key, implementation_count, nome da interface); 0 divergências | PASS |
| C7 | Re-execução independente do join em 30 sites: conjuntos idênticos (type_index, slot) | PASS |
| C8 | M dos joined: M=0 em 8.051, M>0 em 5.310, máximo 70; method_index_discrepancy 0 | PASS |
| C9 | joined_empty: 98 interfaces, nenhuma com entradas no censo | PASS |
| C10 | Amostra estratificada (n=260): 259 concordam; 1 divergência adjudicada como erro do trabalhador (0x2dfd358) | PASS com 1 miss |
| C11 | Re-derivação integral (83.719): 83.459 concordam; 260 misses reais do trabalhador; 187 falsos positivos meus; 29 artefatos meus de range | PASS com misses (D-B1, D-B2) |
| C12 | Caso 0x1ad72d4: loop + ldrsw/add lsl #4/add #0x138/ldp/blr, M=0, slow path bl 0x1b7ba44; GOT 0x41ad0f8 → token tag 1 idx 21721 → System.IDisposable (typedef 6513, method_count 1); tipo 11 offset 5, slot 5, 1.037 impls | PASS |
| C13 | Caso 0x1cb969c (forma helper): adrp 0x1cb963c + ldr 0x1cb9640 + bl 0x1b886fc em 0x1cb9644; GOT 0x41ad0f8, joined, 1.037 impls | PASS |
| C14 | Caso 0x1cb9dc8 (restore de epílogo): GOT direct adrp 0x1cb9bc4 + ldr 0x1cb9bc8; ldp [sp] + ret em 0x1cb9cec–0x1cb9cfc ficam após o BLR; joined, 1.037 impls | PASS |
| C15 | Caso 0x1c638b8: bloco de match com `add w9,w9,#0xb` (sxtw #4), M=11, PWC.Level.ILevelAvatar, 6 impls; b.eq fora da janela, como anotado | PASS |
| C16 | Caso 0x20bb5e4: match com M=3 (slow path mov w2,#3), no_interface_got, interface de campo/RGCTX | PASS |
| C17 | Caso 0x1c8e360 (citado nas notas): interface joined, System.IDisposable, M=0, 1.037 impls | PASS |
| C18 | HomePlayButton 0x2058174: palavra 0xd63f0100 = BLR x8; rela addend 0x42eb4d8 dentro do bloco não-token; qword 0x3a880b67b94ccb98; no_join unknown_non_token_block | PASS — irrecuperável estaticamente, confirmado |
| C19 | Bloco não-token: varredura integral dos 6.390 qwords — 432 tokens tag 1, 0 plausíveis; 361 tokens tag 3, 0 plausíveis | PASS (números das notas exatos) |
| C20 | Resíduo não-token (2 sites), tag inesperada (0x23ac580: tag 3 idx 36361) re-derivados e idênticos ao trabalhador | PASS |
| C21 | Method_index fora do intervalo: 7× ITransform (M=22, 23, 44; method_count=3, conferido via metadata) + 1× IEnumerator (M=5, method_count=3) | PASS — abstenção correta |
| C22 | Tag inesperada: 6 sites; 4 partilham GOT 0x41fff60, tag 6, idx 87412; tags 3, 5, 6 | PASS |
| C23 | Method_index em registrador: 3 sites (w20×2, w21×1), todos em no_interface_got | PASS |
| C24 | Bloco de match partilhado: 0x3e589a4, abstinência deliberada documentada | PASS |
| C25 | `klass_to_type.json`: 16.859 entradas, chaves são endereços de Il2CppType, valores 0..16.858 — não é mapa klass→type | PASS (achado do trabalhador confirmado) |
| C26 | D1 (Onda A): censo citado 16.859 tipos / 221.020 slots (219.605 resolvidos) / 18.868 interface offsets / 1.427 interfaces distintas; números antigos (13.264/198.578/16.723) ausentes de result.json e notes.md; sibling_verdict accept registrado | PASS — D1 CORRIGIDO |
| C27 | D2 (Onda A): unknown_reason reescrito nas 6.086 linhas do resíduo | PASS parcial — ver D-B3 |
| C28 | Piloto: 120 linhas [OK] em pilot_out.txt, zero MISMATCH/NOT-FOUND | PASS |
| C29 | `implementations` obsoleto em todas as 83.719 linhas, inclusive joined; join real em join/join_key/implementation_count | FAIL — ver D-B4 |
| C30 | "Slow-path helper único: 0x1b7ba44" | FAIL — ver D-B5 |
| C31 | Hex na prosa com fonte mecânica (0x42e55f8.., 0x1b7ba44, 0x41ad0f8, 0x41fff60, 0x1b886fc, GOT/qword do HPB) | PASS — todos re-derivados aqui |

## Defeitos

### D-B1 — 253 dispatches de interface classificados como `other` (forma `ldr`, não `ldp`) — moderado

- **Evidência:** em `classify_site` (`run_onda_b.py`), `ldr Rcall,[Rs]` com
  disp==0 retorna direto `other/ldr_from_ptr_no_offset`, sem passar por
  `trace_slot_base` — só o `ldp` disp==0 entra na análise da cadeia de
  interface. Minha re-derivação integral encontrou 254 sites `other` com
  a cadeia completa de dispatch de interface; 253 usam o `ldr` simples
  (1 é o b.eq partilhado, abstinência deliberada — C24). Os 3 amostrados
  à mão (0x2dfd358, 0x192e144, 0x2611ca8) mostram loop completo
  (`ldrh [#0x12e]` / `ldr [#0xb0]` / `cmp` / `b.eq` / slow path
  `bl 0x1b7ba44`) e bloco de match; todos os 254 têm o `ldrh #0x12e`
  do loop no método. Dos 253, 252 têm method_index derivável
  estaticamente (173 imediato, 79 M=0 por carga direta; 2 em registrador).
  A forma `ldr` aparece quando só o ponteiro do método é carregado (ex.:
  `ldp q0,q1,[sp]` entre o match e o BLR, ou segundo qword carregado à
  parte com `ldr x3,[x25,#8]`).
- **Impacto:** contagens erradas — interface 19.447 (deveria ser ~19.700),
  other 27.838 (~27.578 com D-B2), delegate 5.795 (~5.802). À taxa de join
  observada (68,7%), ~173 joins a mais seriam alcançáveis. Nada do que foi
  entregue está errado; a cobertura é que está subestimada.
- **Fix-up:** encaminhar o caso `ldr` disp==0 para `trace_slot_base`
  (mesmo caminho do `ldp`), reclassificar e rodar o join nos sites
  reclassificados; corrigir as contagens em `result.json`/`notes.md`.

### D-B2 — 7 invokes de delegate classificados como `other` (janela de corroboração estreita) — menor

- **Evidência:** a corroboração de delegate procura `[base,#0x40]/#0x28`
  apenas nas 14 instruções antes do BLR. Em 7 dos 80
  `delegate_uncorroborated`, a carga corroborante está 16–21 instruções
  antes do BLR (ex.: 0x192b278: `ldr x9,[x8,#0x18]` + `ldr x0,[x8,#0x40]`
  + `ldr x10,[x8,#0x28]` 17 instruções antes do BLR — invoke de delegate
  em loop de lista de invocação, com a base intacta entre as cargas).
  Verifiquei os 80 um a um com critério estrito (sem reescrita da base
  entre as cargas): 7 genuínos, 73 corretamente `other`.
- **Fix-up:** ancorar a busca de corroboração na carga `#0x18` (ou ampliar
  a janela para ~24 instruções com checagem de reescrita da base).

### D-B3 — D2 da Onda A corrigido só no resíduo; `unknown_reason` obsoleto em 77.633 linhas — menor (D2 em aberto parcial)

- **Evidência:** 77.633/83.719 linhas ainda trazem
  `"unknown_reason": "vtable census absent (T024/VTABLE/census not on disk
  at execution time)"` — incluindo **todas as 13.361 linhas joined**, onde
  o motivo é agora positivamente falso (o join foi executado), e todas as
  virtual/delegate/other. Só as 6.086 linhas do resíduo de interface
  (no_interface_got 4.199 + no_join 1.789 + joined_empty 98) receberam a
  causa atual. A afirmação em notes.md — "D2 (corrigido): o
  unknown_reason por linha foi reescrito por esta corrida" — é falsa
  como está escrita.
- **Fix-up:** reescrever (ou remover/nulificar) o `unknown_reason` nas
  linhas joined e nas classes não-interface, e corrigir a frase em
  notes.md para "reescrito nas linhas do resíduo".

### D-B4 — Campo `implementations: "unknown"` em todas as 83.719 linhas, inclusive nas joined — menor

- **Evidência:** confirmação da ressalva do irmão CALLGRAPH. O campo
  `implementations` está obsoleto: vale `"unknown"` até nas 13.361 linhas
  com `join: "joined"`, `join_key` e `implementation_count` preenchidos.
  O join real está em `join`/`join_key`/`implementation_count` (e no
  conjunto em `interface_join_sets.jsonl`), cuja consistência verifiquei
  integralmente (C6). Um consumidor que leia `implementations` conclui
  que nada foi resolvido.
- **Fix-up:** apontar o campo para o join set (ou removê-lo nas linhas
  joined) e documentar em notes.md que `implementations` está obsoleto.

### D-B5 — "Slow-path helper único: 0x1b7ba44" — trivial

- **Evidência:** o próprio log da corrida lista dois helpers
  (0x1b7ba44 ×19.443, 0x1b88d1c ×1); as linhas mostram ainda 3 sites de
  interface joined com `slow_path_helper: null` (0x324009c, 0x3e9591c,
  0x3edf428) e 1 com 0x1b88d1c (0x377a2f4, no_interface_got). Os joins
  desses 3 sites não dependem do slow path e foram verificados (C6/C7);
  é só a frase que está errada.
- **Fix-up:** corrigir a frase em notes.md/result.json para "quase único:
  0x1b7ba44 em 19.443/19.447; 1 site com 0x1b88d1c e 3 sem helper
  registrado".

## Observações (não-defeitos)

- **O1 — "519 interfaces distintas" da revisão da Onda A não bate com o
  arquivo:** `interface_offsets.jsonl` tem 1.427
  `interface_types_index` distintos (1.423 nomes). O número da Onda B
  (1.427) é o correto por contagem do arquivo; o 519 da revisão anterior
  não corresponde a nada nele. Não é erro do trabalhador.
- **O2 —** `interface_status: slow_path_only` não ocorre em nenhuma linha
  (0/19.447); o mecanismo existe no script, mas nenhum site precisou
  dele. `method_index_discrepancy`: 0.
- **O3 —** `used_skipdata: true` em 1 linha apenas.
- **O4 —** meus 29 "BLR-NOT-FOUND" da re-derivação integral foram artefato
  da minha própria derivação de range (fim do FDE antes do site); o
  trabalhador desmonta até `max(site)+4` e decodificou todos os sites
  (0 `decode_failed`, 0 `caller_range_too_large`). Não é erro dele.
- **O5 —** minhas 187 divergências `other → virtual` foram falsos
  positivos do meu classificador (imediato 0x138+16k por coincidência —
  ex. 0x1b39da8 carrega ponteiro de global GOT — ou índice computado,
  ex. 0x192e090). A regra estrita do trabalhador (base tem de ser carga
  de klass) está correta.
- **O6 —** a abstinência no b.eq partilhado (0x3e589a4) é deliberada e
  documentada; o site conta como `other` com a causa registrada.

## Adjudicação do veredito

**accept-partial sustentado.** O que foi entregue verifica integralmente:
o join de 13.361 sites está correto por re-execução independente e por
checagem de consistência total; o resíduo de 6.086 está exato e com causa
documentada por site; o caso HomePlayButton segue irrecuperável
estaticamente; D1 foi corrigido. Os defeitos achados (D-B1, D-B2) são
hiatos de cobertura — 260/83.719 sites (0,31%) — que impedem o `accept`
pleno, mas não rebaixam o trabalho para `pending`: nada do que foi
entregue precisa ser refeito, só completado. Os fix-ups de D-B1 a D-B5
cabem numa re-execução do passo por site; nenhum exige novo desenho.

## Artefatos da revisão

- `review.md` (este arquivo), `review.json`.
- `rev_check.py` + `rev_check.log` + `rev_evidence.json`: scripts e
  evidências da re-derivação (amostra de 260, re-execução do join em 30
  sites, casos à mão, consistência total dos join sets).
