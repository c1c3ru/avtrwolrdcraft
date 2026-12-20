# T024/INTERFACES/dispatch — Onda B: join por site

## Veredito proposto

**accept-partial** — o join por site foi executado para 13.423/19.700 sites de
interface (68,1%), com 1.160 conjuntos distintos e 51.060 implementações
listadas. O resíduo (6.277 sites, 31,9%) fica `unknown` com a causa
documentada por site em `blr_classification.jsonl`. Evidência estática;
sem execução do jogo.

## Fix-ups D-B1–D-B5 (re-execução, ver `fixup.md`)

Corrida 6, `scripts/run_onda_b_fixed.py`, exit 0, sobre a mesma base
(índice rev 2372; insumos com SHA verificado; censo do irmão
`VTABLE/census`, veredito `accept`).

- **D-B1 (moderado, corrigido):** o `ldr` disp==0 agora passa por
  `trace_slot_base` (mesmo caminho do `ldp`) — 253 sites saíram de
  `other/ldr_from_ptr_no_offset` para `interface` (62 joined, 191
  `no_interface_got`). O `b.eq` partilhado (0x3e589a4) segue em
  `other/interface_chain_but_no_loop_beq_shared` (abstenção deliberada).
- **D-B2 (menor, corrigido):** corroboração de delegate ancorada no
  definidor `#0x18`, janela de 24 instruções + checagem de reescrita da
  base — 7 sites saíram de `delegate_uncorroborated` para `delegate`
  (incl. 0x192b278); `delegate_uncorroborated` 80 → 73.
- **D-B3/D-B4 (menor, corrigido):** `unknown_reason` reescrito em todas
  as 83.719 linhas a partir dos dados re-gerados — nulificado nas
  13.423 joined e nas classes não-interface; só as 6.277 linhas do
  resíduo trazem causa. O campo obsoleto `implementations` foi removido
  de todas as linhas de `blr_classification.jsonl`; o join real está em
  `join`/`join_key`/`implementation_count` e nos conjuntos de
  `interface_join_sets.jsonl`.
- **D-B5 (trivial, corrigido):** slow-path helper quase único —
  `0x1b7ba44` em 19.696/19.700 sites de interface; 1 site com
  `0x1b88d1c` e 3 sem helper registrado.

**Desvio medido vs. estimativa da revisão:** a revisão estimou ~173 joins
a mais "à taxa de join observada (68,7%)". O medido é **+62 joins**
(13.361 → 13.423): dos 253 novos sites de interface, 191 (75,5%) caem
em `no_interface_got` — o valor da interface vem de retorno de helper
de runtime (`mov xN,x0` com `x0` de `bl`, forma dominante: 4.063 dos
4.390 `no_interface_got`) ou de carga de campo, não de GOT slot no
método. A taxa de join dos 253 novos sites é 24,5%, não 68,7%; a
estimativa era uma projeção, não um número verificado.

## Contagens finais (corrida 6, `scripts/run_onda_b_fixed.py`, exit 0)

Inventário: 83.719 BLR.

| classe | sites | antes (corrida 5) |
|---|---|---|
| virtual | 30.639 | 30.639 |
| delegate | 5.802 | 5.795 |
| other | 27.578 | 27.838 |
| interface | 19.700 | 19.447 |

Interface (19.700):

| resultado do join | sites | antes |
|---|---|---|
| joined | 13.423 | 13.361 |
| no_interface_got (GOT da interface não resolvido) | 4.390 | 4.199 |
| no_join — bloco não-token | 1.775 | 1.775 |
| joined_empty (interface resolvida, 0 implementadores no censo) | 98 | 98 |
| no_join — token com tag inesperada | 6 | 6 |
| no_join — method_index fora do intervalo da interface | 8 | 8 |

`by_other_kind` (27.578): `function_pointer_parameter` 13.820,
`slot_base_definer_ldr` 5.061 (ex-`ldr_from_ptr_no_offset` reclassificado
por `trace_slot_base`, sem cadeia de interface),
`ldr_non_vtable_offset` 4.833, `blr_reg_is_ldp_second` 2.576,
`helper_returned_pointer` 883, `vtable_imm_but_base_not_klass_load` 185,
`delegate_uncorroborated` 73, `ldp_non_vtable_offset` 47,
`no_definer_in_window` 41, `slot_base_definer_ldp` 31,
`ldr_indexed_mem` 7, `definer_ldur` 6, `slot_base_mov_no_definer` 6,
`vtable_imm_but_base_untraced` 2, `slot_base_no_definer` 2,
`slot_base_definer_cmp` 1, `definer_cmp` 1, `definer_ldrb` 1,
`slot_base_from_bl` 1, `interface_chain_but_no_loop_beq_shared` 1.
`ldr_from_ptr_no_offset` não ocorre mais (0/27.578): todo `ldr` disp==0
passa por `trace_slot_base`.

`method_index` dos joined: M=0 em 8.064; M>0 em 5.359; máximo 70
(antes: 8.051 / 5.310 / 70). Dos 62 joined novos: M=0 em 13, M>0 em 49.
Slow-path helper único: ver D-B5 acima (não mais "único").

## Método

1. **Classificação** — desassembly por chamador (43.256 chamadores
   distintos; capstone 5.0.7 no venv `.venv-capstone`). Cada BLR é
   classificado pelo definidor do registrador chamado:
   - **virtual**: `ldr/ldp Rcall,[Rk,#imm]`, imm = 0x138 + slot·16.
   - **delegate**: `ldr Rcall,[Rdel,#0x18]` corroborado por
     `[Rdel,#0x40]`/`[Rdel,#0x28]` (janela de 24 ancorada no definidor,
     com checagem de reescrita da base — D-B2).
   - **interface**: cadeia `ldrsw/ldr Ro,[Rp]` → `add Ro,Ro,#M` (ou
     `add Ro,Ro,Rw`, method_index em registrador) → `add Rb,Rk,Ro,lsl #4`
     (ou `sxtw #4`) → `add Rs,Rb,#0x138(+16M)` → `ldp`/`ldr Rcall,[Rs]`
     (D-B1: o `ldr` simples também entra), com loop `ldrh [Rk,#0x12e]` /
     `ldr [Rk,#0xb0]` / `cmp entry,iface` / `b.eq match` e slow path
     `mov w2,#M; bl 0x1b7ba44`.
   - **other**: demais indiretos (ponteiro em parâmetro, carga de
     campo, retorno de helper, etc.).
   Duas fases: a fase 1 deriva o endereço do helper de slow path; a
   fase 2 reclassifica com ele conhecido (reconhece slow-path-only).
2. **GOT slot + method_index** — a interface é o operando do `cmp` do
   loop que não é a entrada. Origem rastreada até o início do método:
   - **direct**: `ldr Riface,[Rgot]`; `ldr Rgot,[Rgot,#off]`; `adrp`.
   - **helper**: `mov Riface,x0` após `bl 0x1b886fc` (resolve a entrada
     de usos para `Il2CppClass*`); x0 vem de `adrp`+`ldr` (GOT).
   - **cached**: valor do GOT guardado em registrador callee-saved ou
     restaurado de `[sp]` em epílogo (o restore é pulado quando um
     `ret` o separa do uso — o bloco retorna e não alcança o BLR,
     caso típico de landing pad após o epílogo).
   - `method_index` = M do `add Ro,Ro,#M` + M do `add Rs,Rb,#0x138+16M`,
     conferido contra o slow path (`mov w2,#M`); divergência vira
     `method_index_discrepancy` (0 nesta corrida).
3. **Join** — GOT slot → `.rela.dyn` addend → qword da tabela de usos
   (bit0==1: token tag 1 → índice no array runtime `types`, 46.980
   entradas; bit0==0: ponteiro resolvido → mapa `Il2CppType → índice`).
   `interface_types_index` + `method_index` → `interface_offsets.jsonl`
   (offset por implementador) → slot = offset + method_index em
   `vtable_slots.jsonl`. Conjuntos distintos em
   `interface_join_sets.jsonl` (1.160).
4. **D-B3/D-B4 (pós-processo no gerador):** `unknown_reason` nulificado
   nas linhas joined e não-interface; `implementations` removido de
   todas as linhas — reescrita a partir dos dados re-gerados, nunca
   edição manual de linhas.

## Correções D1 e D2 (revisão da Onda A)

- **D1 (material, corrigido):** os números do censo usados agora são os
  corretos — **16.859 tipos, 221.020 slots (219.605 resolvidos), 18.868
  interface offsets, 1.427 interfaces distintas**; veredito do irmão
  `VTABLE/census`: **accept**. Os números errados da Onda A (13.264 /
  198.578 / 16.723) não aparecem mais em `result.json` nem nestas notas.
- **D2 (corrigido, agora integralmente):** o `unknown_reason` foi
  reescrito em **todas** as linhas por esta corrida — nulificado nas
  joined e nas classes não-interface, causa atual nas 6.277 linhas do
  resíduo. A frase da corrida 5 ("reescrito por esta corrida") era falsa
  como estava escrita; a reescrita completa é desta corrida 6 (D-B3).

## Achados

- **`klass_to_type.json` não é o que o nome diz** (contra a nota da Onda
  A): as chaves são endereços de **Il2CppType** e os valores são índices
  no array `types` 0..16.858; não identifica classe por endereço de
  `Il2CppClass`. Não foi usado. O script constrói o próprio mapa
  `{Il2CppType → índice no array types}` (46.980 entradas) a partir da
  tabela `types`.
- **Bloco não-token `0x42e55f8..0x42f1da0`** (6.390 entradas): validado
  estatisticamente — dentro dele, 0/432 tokens tag 1 e 0/361 tag 3 têm
  índice plausível (<46.980 / <120.743); fora dele tokens e ponteiros
  decodificam. Um GOT slot cujo addend cai no bloco só é aceito se o
  qword for um token estritamente válido (tag 1, índice < 46.980);
  todo o resto é `unknown_non_token_block`.
- **Capstone devolve x29 como `fp` e x30 como `lr`** (verificado pelos
  IDs de registrador): `reg_num` mapeia `fp`→29 e `lr`→30.
- **`ldp` pós-indexado** (`ldp x30,x25,[sp],#0x40`) tem o operando de
  memória como penúltimo, não último: o salto de restore de epílogo
  procura o operando MEM em qualquer posição.
- **5→8 sites com method_index fora do intervalo**: 7×
  `UnityEngine.UIElements.ITransform` (M=22, 23, 44; 3 métodos) e 1×
  `System.Collections.IEnumerator` (M=5; 3 métodos). Fast e slow path
  concordam em M. Verificação manual: o bloco de `ITransform` na
  vtable é exatamente 3 slots (offset 88: `get_position`,
  `set_position`, `get_scale`); o slot 88+22=110 já é outro método ou
  não está no censo. O join abstém-se corretamente — listar o slot 110
  como implementação de `ITransform` seria falso. Causa raiz provável:
  a identidade da interface resolvida via GOT não corresponde à
  interface do dispatch nesses sites; precisa de validação em runtime.
- **6 sites com tag inesperada**: uso tag 3 (`MethodDef`), 5
  (`StringLiteral`) e 6 (`MethodRef`), não `TypeInfo` — o GOT slot não
  é uma entrada de tipo, logo a identidade da interface não é
  derivável dele. (4 dos 6 partilham o GOT `0x41fff60`, tag 6,
  índice 87412.)
- **`ldp_addr` em `got_evidence`**: para os sites D-B1 (forma `ldr`),
  o campo guarda o endereço do `ldr` (não de um `ldp`); o nome da
  chave foi mantido por estabilidade de esquema.

## Resíduos quantificados

### `no_interface_got` — 4.390 sites

A interface não vem de um GOT slot neste método. Corte mecânico a
partir do artefato (`got_evidence.origin_kinds`, operando-interface do
`cmp` do loop — o outro operando é a entrada, `ldur [x10,#-8]`):

| kind do operando-interface | sites |
|---|---|
| other (definidor `bl`/`mov`/etc. — valor de runtime, não GOT) | 4.356 |
| param (sem definidor no método) | 24 |
| struct (carga de campo / caminhada de struct) | 10 |

Diagnóstico por forma do definidor (`scripts/diag_no_got_fixed.py`,
`diag_no_got_fixed.log`, 4.390 sites): `mov xN,x0` com `x0` de retorno
de `bl` em 4.063 (forma dominante — o klass da interface é devolvido
por helper de runtime, ex. `bl 0x1b887e0` e `bl 0x1b7b940`, cujo
argumento é parâmetro/RGCTX); `ldr xN,[xM]` (campo) em 316; `mov` de
registrador com origem em campo em 9; sem definidor em 2.
Dos 191 novos (D-B1): kind other 189, param 2 — mesma família de causa
do resíduo antigo; nada neles é GOT slot perdido por bug do gerador.

### Demais resíduos de interface

- **Bloco não-token — 1.775**: GOT slot resolve para entrada da tabela
  de usos dentro de `0x42e55f8..0x42f1da0`; identidade irrecuperável
  estaticamente. Inclui o caso HomePlayButton (abaixo).
- **joined_empty — 98**: interface resolvida, mas o censo não lista
  nenhum implementador (ex.: `System.ComponentModel.IContainer`,
  `System.ICustomFormatter`, `PWC.IGameObjectLinkListener`,
  `TMPro.ITextPreprocessor`). Join concluído com conjunto vazio.
- **Tag inesperada — 6**: ver "Achados".
- **method_index fora do intervalo — 8**: ver "Achados".
- **method_index em registrador — 5** (`w20`×2, `w21`×1 antigos + 2
  novos da forma `ldr`): os 5 estão em `no_interface_got` (GOT também
  não resolvido); o slot não é determinável estaticamente.
- **Bloco de match partilhado — 1**: dois `b.eq` apontam para o mesmo
  bloco de carga do offset; atribuição ambígua, abstenção deliberada.

## Caso HomePlayButton (herdado, verificado)

Site `0x2058174` (`Game.Home.HomePlayButton.LoadPlayScene`,
`0x2057fa8`): classe interface, `method_index` 0, GOT slot `0x41c7a98`
(origem direct: `adrp 0x2058114 + ldr 0x205811c`), slow-path helper
`0x1b7ba44`. `.rela.dyn` addend `0x42eb4d8` (dentro do bloco não-token),
qword `0x3a880b67b94ccb98`. Join: `no_join`,
`unknown_non_token_block` — **irrecuperável estaticamente, registrado
como tal, não forçado**. Linha idêntica à da corrida 5, salvo a remoção
do campo obsoleto `implementations` (D-B4).

## Validação por amostragem (leitura direta do desassembly / censo)

- Join conferido à mão: site `0x1ad72d4`, `System.IDisposable`, M=0,
  1.037 implementações; tipo 11, slot 5 →
  `<Start>d__32.System.IDisposable.Dispose` em `vtable_slots.jsonl`
  (match); `interface_offsets.jsonl` tipo 11 offset 5, 5+0=5 (match).
- Forma helper: `0x1cb969c` → `System.IDisposable` via `bl 0x1b886fc`,
  GOT `0x41ad0f8`, joined (1.037 impls).
- Restore de epílogo: `0x1cb9dc8` → `System.IDisposable`, GOT
  `0x41ad0f8`, joined (o `ldp` do epílogo é pulado pelo `ret`).
- `b.eq` fora da janela: `0x1c638b8` →
  `PWC.Level.ILevelAvatar`, M=11, 6 impls; `0x1c8e360` →
  `System.IDisposable`, M=0, joined.
- Campo/RGCTX: `0x20bb5e4` — interface de `ldr x1,[x23]`, x23 de
  caminhada de struct; `no_interface_got`, causa documentada.
- D-B1 (forma `ldr`, novos joined): `0x2ebfcfc` →
  `UnityEngine.ResourceManagement.ResourceProviders.IResourceProvider`,
  M=3, 10 impls; `0x39e7a3c` →
  `...ISceneProvider`, M=2, 1 impl; `0x3b2cea8` →
  `Unity.Networking.Transport.INetworkProtocol`, M=0, 3 impls.
- D-B1 (forma `ldr`, novos `no_interface_got`): `0x192e144` — interface
  de `mov x1,x0` com `x0` de `bl 0x1b887e0` (argumento sem definidor no
  método); `0x2611ca8` — interface de campo (`ldr x8,[x20,#0x38]`).
- D-B2: `0x192b278` agora `delegate` (corroboração 17 instruções antes
  do BLR); os 7 novos delegates são `0x192b278`, `0x192b894`,
  `0x194d494`, `0x194dab0`, `0x194e114`, `0x2b38bb4`, `0x3ce21c4`.
- Piloto (antes da corrida): 120/120 BLR decodificaram com registrador
  conferido, zero `BLR-NOT-FOUND`/`MISMATCH`.

## Bugs encontrados e corrigidos durante a Onda B

1. `offset_definer_not_load`: o definidor de Ro podia ser
   `add Ro,Ro,#M` (ou `add Ro,Ro,Rw`) — o trace parava aí e
   classificava o site como `other`. Fix: atravessar os adds e
   continuar até a carga. (Era a causa de todos os sites de interface
   com M>0 estarem como `other` e de `method_index` ser sempre 0.)
2. `find_slow_path_m`: guardava o último `bl`/`mov w2` até o `ldp`;
   fix: primeiro `bl` após o `b.eq` + `mov w2` mais próximo antes
   dele. (Eliminou as 12 discrepâncias fast/slow.)
3. `resolve_got`: tokens com tag inesperada dentro do bloco não-token
   eram classificados como `unknown_unexpected_token_tag`; fix: o
   bloco é checado primeiro — só token estritamente válido é aceito.
4. Cadeia do GOT: janela estendida até o início do método (GOT
   carregado no prólogo e reusado via callee-saved); forma helper
   (`bl 0x1b886fc`); salto de restore de epílogo separado por `ret`;
   aliases `fp`/`lr`; operando MEM do `ldp` pós-indexado.
5. `b.eq` do loop: busca no método inteiro quando fora da janela de
   60, só com exatamente um `b.eq` para o bloco (partilhado → abstenção).
6. **D-B1 (fix-up):** `ldr` disp==0 encaminhado para `trace_slot_base`
   (antes retornava `other/ldr_from_ptr_no_offset` sem análise).
7. **D-B2 (fix-up):** corroboração de delegate ancorada no definidor,
   janela 24 + checagem de reescrita da base (antes: janela 14
   ancorada no BLR, sem checagem).
8. **D-B3/D-B4 (fix-up):** `unknown_reason` nulificado nas joined e
   não-interface; `implementations` removido de todas as linhas
   (pós-processo no gerador, a partir dos dados re-gerados).

## Artefatos

- `blr_classification.jsonl` (83.719 linhas, uma por site, com
  `class`, `interface_got_slot`, `method_index`, `got_evidence`,
  `got_resolution`, `join`, `unknown_reason` — `null` fora do resíduo).
- `interface_join_sets.jsonl` (1.160 conjuntos distintos).
- `result.json` (veredito `accept-partial`, contagens, censo,
  `slow_path_helpers` observados).
- `notes.md` (este arquivo).
- `scripts/run_onda_b_fixed.py` (gerador corrigido;
  `scripts/run_onda_b_fixed.diff` = diff vs. o gerador da corrida 5;
  `pilot_disasm.py`, `diag_no_got.py` auxiliares inalterados;
  `diag_no_got_fixed.py` = `diag_no_got.py` reapontado para este
  diretório). `run_fixup.log` com a saída da corrida 6,
  `diag_no_got_fixed.log` com o diagnóstico do resíduo.
- `fixup.md` (relato dos fix-ups, antes/depois e decisão sobre
  `t024_common.py`).

## Limites

- Evidência estática apenas; nenhuma validação em runtime. Os joins
  listam implementações possíveis por site conforme o censo do irmão
  (`VTABLE/census`, veredito `accept`); a implementação efetiva em
  runtime depende do tipo do receptor.
- O inventário de 83.719 BLR é o da Onda A; `T022`/`T023` seguem
  pendentes fora deste filho (ver `unknown_ids` em `result.json`).
- Nenhuma escrita no GitHub foi feita por este trabalho.
