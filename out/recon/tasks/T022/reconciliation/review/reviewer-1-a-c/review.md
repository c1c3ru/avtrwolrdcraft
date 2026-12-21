# Revisão Independente 1 — Reconciliação do T022 (Trabalhadores A e C)

**Revisor:** REVISOR INDEPENDENTE 1 · **Data:** 2026-12-21 ~02:45 -03
**Escopo:** adjudicar os veredictos propostos pelo trabalhador A (R1/R2) e pelo
trabalhador C (R5/R6 + 6 filhos bounded). Nada escrito no GitHub. O clone
`~/workspace/avtrwolrdcraft` não foi tocado (nem lido). Nenhuma chamada ao GitHub.

## 1. Método

Script próprio, escrito do zero para esta revisão
(`reviewer1.py`, neste diretório): parser ELF64/AArch64 (LOADs, seções,
SHT_RELA, `R_AARCH64_RELATIVE` = 1027) + parser de metadata v31 (31 pares de
header, tabelas `methods` stride 36, `types` stride 88, `images` stride 40)
+ `zipfile` para re-hash dos payloads dentro dos APKs. Não reutilizei
`worker_a.py` nem `recon_il2cpp.py` para derivar — li o `worker_a.py` apenas
para auditar o método dele (foi assim que encontrei D1, abaixo).

**97 checks independentes, 97 PASS.** Derivação completa em
`reviewer1_derivation.json` (mesmo diretório).

### O que foi re-derivado (não apenas conferido)

- **SHAs** dos 4 insumos por re-hash: `libil2cpp.so` b63661fa…,
  `global-metadata.dat` 1ea14cf5…, `metadata_methods.jsonl` 7d6a73ce…,
  `assembly_csharp_methods.jsonl` 30dbb43d… — todos batem com a base.
- **ZIP:** `libil2cpp.so` é o membro índice 2 do `split_config.arm64_v8a.apk`
  (crc32 `a8245777`); `global-metadata.dat` é o índice 36 do `base.apk`
  (crc32 `6beb8e2d`) — ambos re-hashados a partir do payload extraído do APK.
  Os 2 APKs locais foram re-hashados (`base.apk` c7edf76f…, arm64 5c304f88…).
- **Os 5 joins do piloto**, cadeia completa token → RID → MethodDef →
  owner → slot RELA → VA → file_offset → 16 bytes, comparados contra
  `review_navigation_wave2.json` e contra o censo.
- **Censo Assembly-CSharp completo:** derivação dos 36.421 métodos e
  comparação **linha a linha com 14 campos** (incluindo `flags`,
  `implementation_flags`, `slot`, `generic_container_index`).
- **Inventário T013 membro a membro:** 192/201 membros verificados contra o
  ZIP real (índice, nome, bytes, compressed_bytes, crc32, sha256 do payload)
  — **0 divergências**. Os 9 membros do datapack não puderam ser verificados
  por payload (APK de 1,5 GB ausente localmente).
- **metadata_methods.jsonl:** 120.743 linhas; 10.336 nulos recontados;
  as 36.421 linhas de Assembly-CSharp comparadas campo a campo com o censo
  (token, tipo, nome, índice, VA, file_offset) — 0 divergências.

## 2. Re-derivações — números-chave

| Contagem | Re-derivado | Censo / bootstrap |
|---|---|---|
| Métodos Assembly-CSharp | 36.421 | 36.421 |
| Ponteiros não-nulos | 35.831 | 35.831 |
| Ponteiros nulos | 590 (89 genéricos) | 590 |
| VAs únicos não-nulos | 35.831 (0 duplicados) | 35.831 |
| RIDs dos tokens | densos 1..36.421 | idem |
| VA mín / máx | 0x1c51210 / 0x23dcc04 | idem |
| VAs fora do LOAD exec. / desalinhados (%4) | 0 / 0 | idem |
| Slots com qword ≠ 0 no arquivo | 0 (todos leem 0x0) | — |
| Slots com RELA RELATIVE | 35.831 (= não-nulos) | — |
| RELA `R_AARCH64_RELATIVE` no ELF | 477.256 | 477.256 |
| Métodos totais (96 imagens) | 120.743 | 120.743 |
| Nulos totais (96 imagens) | 10.336 | 10.336 |
| CodeGenModule | module 0x3fccf10, name 0xB45802, count 36.421, pointers 0x4280260 | idêntico ao bootstrap |
| `.dynsym` | 59.160 B, file_offset 74.580.160 | — |

Piloto (5 joins) — todos conferem, VA / file_offset / 16 bytes:

| token | método | VA | file_offset |
|---|---|---|---|
| 0x060054ef | Game.Home.HomePlayButton.LoadPlayScene | 0x2057fa8 | 0x2053fa8 |
| 0x060056fe | PWC.GameSceneManager.LoadScene | 0x20728d4 | 0x206e8d4 |
| 0x060056ff | PWC.GameSceneManager.LoadSceneImplement | 0x2072cc8 | 0x206ecc8 |
| 0x06005708 | PWC.GameSceneManager.GetCurrentWorldSceneName | 0x2073238 | 0x206f238 |
| 0x06006081 | PWC.World.Buildings.WorldBuilding.ClickOnLevel | 0x2108e90 | 0x2104e90 |

Inventário T013 — conferido: 201/201 entradas (182 + 10 + 9); entry_kinds
`manifest 3, resource_table 1, dex 1, elf 5, il2cpp_metadata 1, png 65,
unityfs 2, unknown 123` (soma 201); classificados 78; unknown 123 =
212.009.370 B; ELF total 95.076.360 B; UnityFS total 1.349.553.288 B;
5 grupos de duplicate_payloads resolvidos (nenhum envolve código);
20 assets ofuscados confirmados (índices 22–34 e 47–53, soma 4.766.739 B);
datapack `8da06aab…` (1.333.310.829 B) e `data.unity3d` `da96c7f3…`
(16.242.459 B). Índice rev 2389; contagens 747/11/165/20/1/944.

## 3. Vereditos adjudicados

| Item | Proposto | Adjudicado | Motivo resumido |
|---|---|---|---|
| R1 — piloto | accept | **accept** | 5 joins re-derivados, 0 divergências |
| R2 — recount 36.421 | accept | **accept** | Contagens + comparação 14 campos, 0 divergências (ver D1) |
| R5.1 — insumos ancorados | accept | **accept** | Re-hash a partir dos payloads dos APKs |
| R5.2 — 3 APKs | accept | **accept** | 201/201; ressalva: datapack SHA é registro-contra-registro |
| R5.3 — 5 ELFs + metadata | accept | **accept** | SHAs conferem com baseline e com re-hash via ZIP |
| R5.4 — 123 unknown | accept-partial | **accept-partial** | 0 .so/.dll por nome; resíduos de blobs não abertos mantidos (ver D3) |
| R5.5 — datapack | pending | **pending** | Identidade provada; relação com código não provada nem refutada |
| R6.a — universo .dynsym | accept-partial | **accept-partial** | Join não usa .dynsym; nativas fora do metadata seguem sem índice |
| R6.b — aliases | pending | **pending** | Sem methods.jsonl não há artefato para auditar |
| R6.c — filhos unknown | pending (bloq.) | **pending (bloq.)** | `unknown_ids` vazio; regiões documentadas sem filho |
| R6.d — methods.jsonl | pending (bloq.) | **pending (bloq.)** | Ausente do repo; só local |
| R6.e — intervalos exec. | pending (bloq.) | **pending (bloq.)** | Sem artefato; e o R-X está subestimado (ver D2) |
| **Pai T022** | pending | **pending** | 1 filho done de escopo estrito; outputs e acceptance abertos |

Nenhum veredito proposto foi rebaixado ou elevado — todos confirmados.
As divergências abaixo não mudam vereditos; D2 exige correção de escopo
de filho antes da atribuição.

## 4. Divergências encontradas

### D1 — Worker A: "14 campos comparados" na R2, mas o código compara 10 (média)

O `result.json` do trabalhador A lista 14 campos em
`fields_compared_per_row` (`method_definition_index`, `declaring_type`,
`name`, `token`, `parameter_count`, `flags`, `implementation_flags`,
`slot`, `generic_container_index`, `pointer_slot_vaddr`,
`pointer_via_relative_relocation`, `vaddr`, `file_offset`,
`first_16_bytes`). O `worker_a.py` (seção R2) compara de fato 10 — faltam
`flags`, `implementation_flags`, `slot`, `generic_container_index`.
**Fechado por esta revisão:** minha comparação própria cobre os 14 campos
em todas as 36.421 linhas — **0 divergências**. O veredito R2 `accept` se
mantém; o registro do trabalhador A deve ser corrigido para 10 campos
(ou a comparação refeita).

### D2 — O R-X tem 2 LOADs, não 1: total 40.378.388 bytes, não 40.374.292 (média)

O worker C (R6.e) e o filho EXEC-INTERVALS proposto tratam o segmento R-X
como só o LOAD principal (file_offset 0x1910d6c, 40.374.292 B, seções
`.text` + `il2cpp` + `.plt`). O ELF tem um **segundo LOAD R-X**: file_offset
0x471c000, vaddr 0x4730000, **4.096 B**, com **70 bytes não-zero** e aparência
de código AArch64, **sem nenhuma seção cobrindo o intervalo** (verificado
contra o cabeçalho de seções). Nenhum VA de método aponta para lá
(máx VA 0x23dcc04), então o censo não é afetado — mas o escopo da
classificação de intervalos precisa cobrir os 2 LOADs (total 40.378.388 B),
e o segundo LOAD é, por si, uma região não explicada a classificar.

### D3 — Worker C: composição por extensão dos unknown do base.apk soma 111, não 112 (baixa)

`notes.md` §2.4 lista para o base.apk: 36 `.xml`, 18 `.version`,
17 `.properties`, 7 `.kotlin_builtins`, 2 `.json`, 4 `.dat`, 1 `.db`,
1 `.binarypb`, 24 sem extensão, 1 `stamp-cert-sha256` — soma 111. O base.apk
tem **112** unknown. Três erros de detalhe: (a) `stamp-cert-sha256` foi
contado 2 vezes — ele já está dentro dos 24 sem extensão; (b) falta
`META-INF/com.android.games.engine.build_fingerprint` (68 B);
(c) falta `assets/bin/Data/boot.config` (205 B, `.config`).
As contagens principais (123/201) e a conclusão (nenhum código por nome)
não são afetadas.

### D4 — Worker A: pares de header 31..39 não são header (baixa)

O header v31 tem 31 pares (0..30, 256 bytes). Os pares 31..39 listados em
`worker_a_derivation.json` são leitura além do header (dados de
stringLiteral). Sem impacto nos resultados.

### D5 — Baseline T001 não traz SHA-256 para 3 membros, não 2 (baixa)

O worker C registra que os 2 UnityFS não têm sha256 no baseline. Na
verdade são 3: `data.unity3d`, `datapack.unity3d` **e `classes.dex`**
(só bytes + crc32). Os SHAs desses 3 no inventário T013 são auto-afirmados
pelo inventário. Os 2 verificáveis localmente (`data.unity3d`,
`classes.dex`) foram re-hashados por mim via ZIP — conferem. O datapack
segue sem re-hash de payload (APK ausente localmente).

## 5. Filhos propostos pelo trabalhador C — decisão

### T022/UNKNOWN/ZIP-123 — APROVAR COM AJUSTES

Bem delimitado: as 123 entradas `kind=unknown` (212.009.370 B), classificação
por inspeção de conteúdo (não só assinatura externa), abertura obrigatória
dos 2 diretórios UnityFS, lista explícita de itens. Não refaz o inventário
ZIP externo. Ajustes: (1) incluir explicitamente na triagem os 2 itens
omitidos na composição do worker C — `META-INF/com.android.games.engine.build_fingerprint`
e `assets/bin/Data/boot.config`; (2) manter o gate pré-atribuição de ler o
shard T008 (possível sobreposição UnityFS/assets ainda não descartada);
(3) registrar que a abertura dos UnityFS depende do payload do datapack APK
(1,5 GB, ausente localmente) via procedimento do doc T013.
**Bloqueios declarados:** nenhum — correto; os insumos já estão no repo via
T013/T001. **Duplicação:** não duplica T013 (não refaz inventário) nem T008
(triagem de código-relevância, não execução Unity/Android).

### T022/UNKNOWN/EXEC-INTERVALS — APROVAR COM CORREÇÃO DE ESCOPO

Método bem delimitado (partição sem lacuna/sobreposição, sem inferir
extensão de corpo a partir do próximo ponteiro). **Correção obrigatória
antes de atribuir:** o escopo diz "os 40374292 bytes do R-X" — o R-X real
são **40.378.388 bytes em 2 LOADs**; incluir o segundo LOAD
(file_offset 0x471c000, vaddr 0x4730000, 4.096 B, sem seção, 70 bytes
não-zero) como intervalo(s) próprio(s) e corrigir a soma de aceitação para
40.378.388 (ver D2). **Bloqueio declarado correto:** o fechamento depende
de `assembly_csharp_methods.jsonl` no repo; o escopo reduzido (5 pilotos +
contagens do bootstrap) pode começar. Não duplica T008/T013.

### T022/UNKNOWN/NULLPTR-ALL — APROVAR COMO PROPOSTO

Bem delimitado: os 10.336 nulos do cross_image_index (120.743 métodos,
96 imagens), incluindo os 590 de Assembly-CSharp; classificação por flags
do metadata ou registro unknown próprio; não re-mapeia não-nulos. A contagem
10.336 foi confirmada independentemente por mim no `metadata_methods.jsonl`
local. **Bloqueio declarado correto:** `metadata_methods.jsonl` só existe
localmente (SHA completo conferido por mim: 7d6a73ceae5f…) — sem ele não há
trabalho a fazer. Não duplica T008/T013.

### T022/UNKNOWN/NATIVE-NONMETA — APROVAR COMO PROPOSTO

Bem delimitado: nativas fora do metadata nos 5 ELFs (libil2cpp.so fora do
join MethodDef, incluindo `.dynsym` — existência confirmada: 59.160 B,
file_offset 74.580.160 — e os outros 4 ELFs) + fronteira `classes.dex`
registrada e **não** mapeada. Veredito explícito sobre Burst↔C# sem afirmar
mapeamento MethodDef. **Gate declarado correto:** leitura do shard T008
antes de atribuir, para não duplicar o escopo do `classes.dex`. O escopo do
T008 é desconhecido neste material (só o ponteiro do shard:
`reports/recon/tasks/T008.json`, sha256 `fa7a1048…`); a proposta trata isso
corretamente como gate, não como bloqueio do desenho.

### T022/METHODS-JSONL — APROVAR COMO PROPOSTO

Bem delimitado: gerar `methods.jsonl` com 120.743 linhas (1 por MethodDef),
join quando houver ponteiro, null com classe quando não houver, dedupe por VA
com campo `aliases`, nenhuma afirmação de `body_extent`. Todos os números de
aceitação foram confirmados independentemente por mim (36.421 / 35.831 /
590 / 10.336 / 0 VAs duplicados em Assembly-CSharp). **Bloqueio declarado
correto:** depende de `metadata_methods.jsonl` e `assembly_csharp_methods.jsonl`
no repo (ou cópia verificada com SHA completo). A relação com NULLPTR-ALL
(paralelo ou pré-requisito, decisão do coordenador) é adequada. Não duplica
T008/T013.

### T022/REVIEW/T013-X — APROVAR COMO PROPOSTO

Bem delimitado: re-hash independente dos 2 insumos + 5 ELFs + 3 APKs e
recontagem 201/78/123, sem re-abrir UnityFS nem re-classificar unknowns,
sem certificar o pai. Sobreposição parcial com esta revisão (que já
re-hashou 192/201 membros via ZIP local), mas **não redundante**: o valor
distintivo do T013-X é o re-hash do payload do datapack APK (1,5 GB, ausente
localmente), que esta revisão não pode fazer, e o registro in-repo da
validação do R5. Não duplica T008/T013.

## 6. Verificação de duplicação de escopo (T008 / T013)

- **T008:** escopo desconhecido neste material — apenas o ponteiro do shard
  em `_index.json`. Nenhum filho proposto duplica escopo conhecido do T008;
  NATIVE-NONMETA e ZIP-123 carregam corretamente o gate de leitura do T008
  antes da atribuição (por causa do `classes.dex` / UnityFS / assets).
- **T013:** nenhum filho refaz o inventário T013. ZIP-123 fecha, na prática,
  o aceite do próprio T013 para código-relevância — dependência cruzada já
  sinalizada pelo worker C; o coordenador deve registrar que o aceite final
  do T013 passa por esse filho, sem que ele seja um filho do T013.

## 7. O que NÃO foi verificado

- `methods.jsonl` ausente do repo (404): reafirmado a partir da base
  verificada do coordenador; este revisor não refez o teste (sem acesso ao
  repo nesta tarefa).
- Payload do `split_UnityDataAssetPack.apk` (1.537.516.203 B): APK ausente
  localmente. SHA do APK, SHAs/CRCs dos seus 9 membros e conteúdo interno
  dos UnityFS não re-hashados nem abertos.
- Conteúdo/escopo do T008: shard não está no diretório de reconciliação.
- Semântica de qualquer método (piloto incluído); extensão de corpo; alvos
  de chamadas indiretas/virtuais/interface; RGCTX; comportamento em runtime.
- Disassembly LLVM dos 5 pilotos não refeito (bytes brutos re-lidos e
  comparados; disassembly pertence ao `review_navigation_wave2.json`).
- Conteúdo do segundo LOAD R-X (4.096 B, VA 0x4730000): apenas constatado
  que tem 70 bytes não-zero com aparência de código AArch64; não
  disassemblado nem classificado.
- Estado do repo no GitHub além da base verificada entregue (main rev 2389,
  PR #246): nenhuma chamada ao GitHub foi feita.
- Conteúdo interno dos 2 UnityFS, dos 20 assets ofuscados, de
  `resources.resource` / `sharedassets13.resource` / `android-devices.db`:
  não abertos por ninguém até aqui.

## 8. Resíduos para o coordenador

1. Corrigir o escopo do EXEC-INTERVALS para 40.378.388 bytes / 2 LOADs R-X
   antes de atribuir (D2).
2. Decidir o destino dos `.jsonl` locais (`metadata_methods.jsonl`
   7d6a73ceae5f…, `assembly_csharp_methods.jsonl` 30dbb43d44e8…) — sem eles no
   repo, NULLPTR-ALL, METHODS-JSONL e o fechamento do EXEC-INTERVALS seguem
   bloqueados.
3. Ler o shard T008 antes de atribuir ZIP-123 e NATIVE-NONMETA (gate, não
   bloqueio de desenho).
4. Registrar a dependência cruzada: o aceite final do T013 passa pelo filho
   T022/UNKNOWN/ZIP-123.
5. A citação "T029" no `review_navigation_wave2.json` não corresponde a
   nenhuma tarefa no censo (provável erro de digitação na revisão original);
   nada a corrigir no T022, só registrar.

## 9. Artefatos desta revisão

- `review.json` — vereditos adjudicados por item, checks, divergências,
  decisão sobre cada filho.
- `review.md` — este documento.
- `reviewer1.py` — script próprio de re-derivação (97 checks).
- `reviewer1_derivation.json` — saída mecânica completa da re-derivação.
