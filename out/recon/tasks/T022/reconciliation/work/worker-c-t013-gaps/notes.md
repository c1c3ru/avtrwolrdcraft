# Worker C — T022 Reconciliation: R5 (T013 × T022) + R6 (gaps de aceite do pai)

> NOTA DE STAGING (proposta de fila T022, rev 2390–2395): esta cópia traz as correções do revisor aplicadas — ver `package_manifest.json`, seção `reviewer_corrections`. O arquivo original em `work/` está intacto.

Trabalhador C, 2026-12-20/21. Só arquivos locais no diretório de reconciliação.
Nada escrito no GitHub. Nenhuma chamada ao GitHub feita por este trabalhador.
O clone local em `~/workspace/avtrwolrdcraft` NÃO foi tocado (nem lido, nem `git status`).

## 1. Método e comandos

Trabalho feito por leitura/parse (Python 3, `json`, `hashlib`) das cópias vivas em
`~/workspace/avtrwolrdcraft-t026/t022-reconciliation/`:

- `reports_recon_t013_apk_members_full.json` — inventário completo da PR #246.
- `docs_T013_APK_MEMBER_INVENTORY.md` — texto da #246.
- `reports_recon_baseline.json` — baseline T001.
- `reports_recon_il2cpp_bootstrap.json` — bootstrap IL2CPP (par libil2cpp/metadata).
- `reports_recon_review_navigation_wave2.json` — revisão independente do piloto.
- `T022.json`, `T013.json`, `_index.json` — cópias vivas da fila.
- `out_recon_tasks_T022_PILOT_INDEX_b63661fa60c2_result.json` e
  `reports_recon_accepted_prerequisites_pilot_index.json` — registro do filho done.

Comandos (todos no diretório de reconciliação, só leitura):

```sh
python3 -c "import json ..."   # estrutura, entry_kinds, duplicate_payloads, membros
sha256sum reports_recon_*.json docs_T013_APK_MEMBER_INVENTORY.md T022.json T013.json _index.json
```

SHAs conferidos por re-hash local (valores copiados da saída, não re-digitados):

| arquivo | SHA-256 |
|---|---|
| `reports_recon_baseline.json` | `4d38fac01457cca71127a285223c09dde8c169ecc649976c3097967c4d77e51b` |
| `reports_recon_il2cpp_bootstrap.json` | `6668aaef31e7d1474fa4504ec40f9649806d147f9d0b1c239f03d141ffa1dd9c` |
| `reports_recon_review_navigation_wave2.json` | `8354afbb94a2be4b1622fa482ca547c0aaf53550f0e3bc2c0f8e15a68565be7a` |
| `reports_recon_t013_apk_members_full.json` | `226f0151407c78011ac88c8b41a606937e2763a6cadee6e084af6e1311e0e556` |
| `docs_T013_APK_MEMBER_INVENTORY.md` | `e22603b8f67c705f0b05046f71c37137840442a1ce76dd4d108c7e244cc638d6` |
| `_index.json` | `67933b539a1315326317a9c8ed40cb6db4868e64fa323ce69069a55574a52eb1` |
| `T022.json` | `007c21e79ce5aec0800c9e9f74366551aec09caa199159d5b76d7b11e46cb34c` |
| `T013.json` | `375880044128050a5d0357407e21e01def07cee5e276a91c326b34f1af6f251a` |

Os três primeiros batem exatamente com os valores já registrados no `T022.json`
(input_refs / evidence_refs): baseline `4d38fac0…`, bootstrap `6668aaef…`,
review `8354afbb…`. O `baseline_sha256` declarado dentro do inventário T013
(`4d38fac01457cca71127a285223c09dde8c169ecc649976c3097967c4d77e51b`) é o SHA-256 do
próprio arquivo `reports_recon_baseline.json` — conferido por re-hash.

Censo reconfirmado: `_index.json` rev `2389`, contagens
done 747 / ready 11 / pending 165 / blocked_external 20 / rejected 1 / total 944.
O `_index.json` traz só shard pointers (path + SHA); os registros T022/T013/T008
foram lidos das cópias `T022.json` / `T013.json`.

## 2. R5 — Cruzamento T013 × T022

### 2.1 Os dois insumos do T022 no inventário físico (R5.1 — accept)

| insumo | APK | índice ZIP | bytes | SHA-256 (conteúdo descomprimido) | crc32 | kind |
|---|---|---|---|---|---|---|
| `lib/arm64-v8a/libil2cpp.so` | `split_config.arm64_v8a.apk` | 2 | 74680624 | `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` | `a8245777` | elf |
| `assets/bin/Data/Managed/Metadata/global-metadata.dat` | `base.apk` | 36 | 16072324 | `1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6` | `6beb8e2d` | il2cpp_metadata |

Ambos os SHAs são **idênticos** aos registrados no `T022/PILOT_INDEX` e no
`il2cpp_bootstrap.json`, e aos `selected_members` do baseline T001.
Identificação do membro é por (APK, índice na ordem central do ZIP) — o
inventário **não** registra o byte-offset do header local ZIP dentro do APK;
`file_offset` aqui deve ser re-derivado por item quando necessário, não
inventado a partir do índice.

### 2.2 Os 3 APKs (R5.2 — accept)

| APK | bytes | SHA-256 | membros | status |
|---|---|---|---|---|
| `base.apk` | 28991662 | `c7edf76ff14254ecab9dc4162962f5d49d8e13be6e2e74e38f7d992f8c77ca07` | 182 | inventoried |
| `split_config.arm64_v8a.apk` | 28984016 | `5c304f889fe02d6544071d5504a275be66c4235ff839b53022a746651cdc71d5` | 10 | inventoried |
| `split_UnityDataAssetPack.apk` | 1537516203 | `66fd0e2732064ddfeaf2d4f596b8f25d81376a703e7b5878c2d9585c5e3ec792` | 9 | inventoried |

`expected_apks` 3 = `inventoried_apks` 3; `expected_zip_entries` 201 =
`inventoried_zip_entries` 201; 182 + 10 + 9 = 201. Os três
`expected_sha256`/`expected_bytes` conferem com o baseline T001 (que também
traz `member_count` 182/10/9 e `duplicate_member_names` [] nos três).
Pacote: `com.pazugames.avatarworld`, versionCode 228, versionName 1.227
(baseline; badging aapt2, assinatura apksigner verificada no T001).

### 2.3 ELFs e metadata (R5.3 — accept)

`entry_kinds`: android_binary_manifest 3, android_resource_table 1, dex 1,
elf 5, il2cpp_metadata 1, png 65, unityfs 2, unknown 123 — soma 201.
Classificados por assinatura: 78; unknown: 123.

Os 5 ELFs, todos em `split_config.arm64_v8a.apk`, `lib/arm64-v8a/`:

| membro | idx | bytes | SHA-256 |
|---|---|---|---|
| `lib_burst_generated.so` | 1 | 444528 | `7429c5c8a1812ae392f4dbc2d971c1d044771646dbec334ff437272437f04e6a` |
| `libil2cpp.so` | 2 | 74680624 | `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728` |
| `libmain.so` | 3 | 6728 | `08908f5de738150bde1103ad7045549480be4a4cc0a06ea31a400fe6306fe6d3` |
| `libpairipcore.so` | 4 | 608896 | `fdd1d4e1a34392b95cd65ed11629002fcc7fabd0f8c0b0ec9757e7b340b487c6` |
| `libunity.so` | 5 | 19335584 | `747a0c0a5e7342b04b27a56dbf1eae5395da24bff785dcabdfac15a8a9971ecc` |

Os 5 SHAs conferem com os `selected_members` do baseline T001.
Total ELF: 95.076.360 bytes. `il2cpp_metadata`: 1 ocorrência (o
global-metadata.dat, §2.1). Nenhum outro ELF em nenhum APK.

### 2.4 Os 123 `unknown` (R5.4 — accept-partial)

Por nome/caminho, **nenhum** arquivo relevante para código executável entre os
123: 0 entradas `.so` fora dos 5 ELFs; 0 outros arquivos de metadata; 0 `.dll`.
Composição (por extensão/caminho; corrigida pelo revisor 1, R1-D3): base.apk — 36 `.xml`, 18 `.version`,
17 `.properties`, 7 `.kotlin_builtins`, 2 `.json`, 4 `.dat` (recursos de DLL,
ver abaixo), 1 `.db`, 1 `.binarypb`, 23 sem extensão, 1 `stamp-cert-sha256`,
1 `META-INF/com.android.games.engine.build_fingerprint` (68 B), 1 `boot.config` (205 B, `.config`);
datapack split — 1 `.json`, 2 `.resource`, 1 sem extensão (`stamp-cert-sha256`),
3 `META-INF/*`; arm64 split — 1 sem extensão, 3 `META-INF/*`. (Base: 112 unknown — `stamp-cert-sha256` estava contado 2×, já dentro dos sem extensão; total 112 + 7 + 4 = 123.)

`duplicate_payloads` (5 grupos, resolvidos para membros):

| SHA (prefixo) | ocorrências | natureza |
|---|---|---|
| `1575e1af4a95f12f…` | base idx 2, 6, 13 | 3× `META-INF/androidx.*.version`, 6 B |
| `59854984853104df…` | base idx 5, 12, 14, 16 | 4× `META-INF/androidx.*.version`, 6 B |
| `ad8650bc9057d9df…` | base idx 7, 9, 10, 11 | 4× `META-INF/androidx.lifecycle.*.version`, 6 B |
| `1d9c2a02a93816ff…` | base idx 181, arm64 idx 6, datapack idx 5 | 3× `stamp-cert-sha256`, 32 B |
| `f827ca66007aa934…` | base idx 143, 144 | 2× XML de ícone (448 B) |

Nenhum grupo envolve código. Total `unknown`: 212.009.370 bytes.

**Resíduo (por que só accept-partial):** o inventário é `static_outer_zip_only`
— classificação por assinatura de formato no ZIP externo, sem abrir conteúdo
aninhado. Não provado (só não-indicado por nome/assinatura) que não há código em:

- 20 membros `assets/<nome-ofuscado>` em `base.apk` (idx 22–34 e 47–53),
  127.584–412.588 B cada, soma 4.766.739 B. Nomes de 16 caracteres
  alfanuméricos, sem extensão — padrão típico de asset ofuscado/empacotado.
  SHAs completos de cada um estão no inventário (ex.: idx 22
  `c27d498e47755f97a997373b482d9160b93a18e6519e4b27fd9c1b676a213632`).
- `assets/android-devices.db` (base idx 35, 1.400.832 B).
- `assets/bin/Data/resources.resource` (datapack idx 3, 202.876.352 B,
  SHA `66965e75f793dce92e721914ec0bedad703e0f5ff7224266e72c850fda5aee9d`) e
  `assets/bin/Data/sharedassets13.resource` (datapack idx 4, 1.309.749 B,
  SHA `00925fd153d7825abfa30867327f1b086e7db656e95671827852dc5ea42a112f`).
- `assets/bin/Data/unity default resources` (base idx 45, 1.121.184 B).
- Os diretórios internos dos 2 UnityFS (§2.5).

Itens sob `assets/bin/Data/` relevantes ao T022, já classificados como
`unknown` por assinatura mas com papel conhecido no bootstrap:

| membro | idx | bytes | papel |
|---|---|---|---|
| `Managed/Resources/*.dll-resources.dat` (4) | 37–40 | 900 / 93.718 / 25.453 / 337.563 | recursos de DLL, não código |
| `RuntimeInitializeOnLoads.json` | 41 | 5.609 | lista métodos de init em runtime — **relevante**: aponta para métodos que o T022 deve incluir (input_and_steps: métodos sem corpo / init) |
| `ScriptingAssemblies.json` | 42 | 4.430 | lista assemblies de script — **relevante**: delimita o universo de imagens (96 no metadata) |
| `boot.config` | 43 | 205 | config de boot |
| `unity_app_guid` | 46 | 36 | guid |

### 2.5 Datapack (R5.5 — pending)

- `assets/bin/Data/datapack.unity3d`: datapack split idx 2, 1.333.310.829 B,
  SHA `8da06aab5a6a227081ac0e906b7d28ce434184b6215c1ecee6ee43b3c63a3dfb`, kind unityfs.
- `assets/bin/Data/data.unity3d`: base.apk idx 44, 16.242.459 B,
  SHA `da96c7f34a3c3974d88954716bb2c33dc576eb26f36c96b63cb427051d586a1a`, kind unityfs.
- Total UnityFS: 1.349.553.288 bytes com diretório interno **não aberto**.

O que o inventário **prova** sobre o datapack: identidade (APK, índice, bytes,
SHA-256 do conteúdo descomprimido, CRC), e que ele é o membro que faltava para
fechar 201/201 (o recorte anterior tinha 192/201, com o split representado só
pelo ponteiro Git LFS). O que **não prova**: se há código executável dentro
dele. O doc T013 é explícito: "o inventário registra sua identidade, mas não
abre seu diretório interno" e "dados aninhados (inclusive diretórios UnityFS),
origens de rede, assinatura de APK e comportamento Unity/Android ficam fora
deste recorte". Em build IL2CPP, o código gerenciado vive compilado no
`libil2cpp.so` e bundles UnityFS normalmente carregam assets (cenas, texturas,
áudio) — mas isso é conhecimento de domínio, **não** evidência do inventário.
Nenhuma relação datapack↔código executável está provada nem refutada aqui.
O filho proposto `T022/UNKNOWN/ZIP-123` cobre a abertura dos diretórios.

### 2.6 O que o inventário físico PROVA sobre os insumos do T022

1. Os dois insumos existem, no APK certo, no índice ZIP certo, com bytes e
   SHA-256 exatos — ancoragem física completa (R5.1–R5.3).
2. Não existe outro `libil2cpp.so`, outro `global-metadata.dat`, outro `.so` ou
   outro arquivo de metadata no conjunto 1.227 (201/201) — o universo de
   insumos do T022 está fechado no nível do ZIP externo.
3. O universo de código nativo é **maior** que o par do T022: 5 ELFs
   (95.076.360 B), dos quais só 1 é insumo do T022; mais `classes.dex`
   (base idx 55, 1.996.756 B, SHA
   `59899a42820a7febbe0c9c3d16eb58df724042b9949cc4f20c313330504372ea`) como
   universo Java/Kotlin separado.

### 2.7 O que o inventário físico NÃO prova

1. Que os 123 `unknown` não contêm código (só assinatura externa; §2.4).
2. Que os bundles UnityFS não contêm código/scripts (diretório interno
   fechado; §2.5).
3. Que `libil2cpp.so`/`global-metadata.dat` extraídos são íntegros além do
   SHA/CRC do ZIP — o inventário não extrai em disco nem executa nada.
4. Nada sobre estrutura interna do ELF, métodos, intervalos executáveis,
   aliases ou semântica — isso é T021/T022, não T013.
5. Nada sobre os APKs 1.230 do aparelho (fora do recorte; doc T013).

## 3. R6 — Gaps de aceite do pai T022, item a item

Texto do pai (`T022.json`): input_and_steps "metadata, ELF, Cpp2IL e bases
existentes; mapear token/definição→ponteiro→VA→offset→intervalos; incluir
locais, wrappers, invokers, thunks, métodos sem corpo e funções nativas sem
metadata."; outputs "`methods.jsonl` e classificação de intervalos
executáveis."; acceptance "não limitar universo ao `.dynsym`; aliases e corpos
compartilhados não inflam métricas; regiões não explicadas geram filhos
unknown."

### (a) Universo limitado ao `.dynsym`? — accept-partial

O join usado **não** usa `.dynsym` como universo: usa a tabela MethodDef do
metadata (120.743 métodos) + ponteiros do CodeGenModule via relocações
RELATIVE (477.256) + LOAD executável. `.dynsym` existe no ELF (59.160 bytes,
file_offset 74.580.160) mas nenhuma evidência nos arquivos revisados mostra
que ele delimite o universo — a palavra `dynsym` sequer aparece no
`review_navigation_wave2.json` (0 ocorrências) e o bootstrap não o cita como
fonte. **Resíduo:** o input_and_steps exige "funções nativas sem metadata" e
o próprio bootstrap registra como limitação: "native functions outside
metadata remain unindexed". Fora do universo atual: os outros 4 ELFs
(`lib_burst_generated.so` — código Burst compilado a partir de C#, 444.528 B;
`libunity.so` 19.335.584 B; `libpairipcore.so` 608.896 B; `libmain.so` 6.728 B)
e, em outro plano, o `classes.dex`. Gap de escopo, não de `.dynsym`.

### (b) Aliases/corpos compartilhados não inflam métricas — pending

No escopo conferido (Assembly-CSharp): `unique_nonzero_method_starts` 35.831
== `nonzero_executable_method_pointers` 35.831, de 36.421 métodos — nenhum
start duplicado entre os ponteiros verificados; nenhuma inflação por alias
demonstrada **nesse** escopo. Mas: (1) `methods.jsonl` não existe (d), então
nenhuma métrica foi computada — não há artefato para auditar; (2) `body_extent`
é `UNKNOWN_not_inferred_from_next_pointer` para todos os métodos mapeados e o
bootstrap afirma "No complete method body size is asserted; next pointer is
not a reliable function bound"; (3) genéricos/compartilhados e nulos "remain
unknown" (590 nulos em Assembly-CSharp; 10.336 nulos em 120.743 métodos);
(4) as outras 95 imagens só têm índice estrutural leve — starts nunca
deduplicados entre imagens. A regra só pode ser aceita quando existir o
artefato com dedupe por VA + lista de aliases.

### (c) Regiões não explicadas geram filhos unknown — pending (bloqueador)

Zero filhos unknown existem (`T022.unknown_ids` [] ; único filho é o
PILOT_INDEX, done, escopo estrito de 5 métodos). Regiões não explicadas já
documentadas e sem filho: 590 ponteiros nulos em Assembly-CSharp; 10.336
ponteiros nulos em 120.743 métodos; body extents desconhecidos nos 35.831
métodos mapeados; funções nativas fora do metadata não indexadas; 123 entradas
ZIP unknown (212.009.370 B); 2 UnityFS com diretório interno não aberto
(1.349.553.288 B); 4 ELFs além do `libil2cpp.so` não examinados. O acceptance
exige a geração; nada foi gerado. Os 6 filhos propostos em
`child_proposals.json` começam a fechar isto — 4 deles são do tipo unknown.

### (d) `methods.jsonl` existe? — pending (bloqueador)

Não. Saída declarada do pai, 404 no repo em todos os caminhos testados (base
verificada do coordenador). Só existem arquivos locais, fora do repo:
`metadata_methods.jsonl` (120.743 linhas) e `assembly_csharp_methods.jsonl`
(36.421 linhas) — **não lidos nem re-hashed por este trabalhador** (fora do
diretório de reconciliação; clone local intocável). O filho PILOT_INDEX/done
cobre 5 métodos e declara: "No method size, semantics or whole-parent
completion inferred", `parent_completion_claimed: false`,
`semantic_equivalence_claimed: false`. A revisão independente
(`review_navigation_wave2.json`) limita o escopo a "Only exact pair identity
and five pilot metadata-to-native structural joins" e afirma: "T021/T022/T029
parents must stay incomplete; only two named prerequisite children accepted."
("T029" sic — texto literal da revisão; não há T029 na base do censo.)

### (e) Classificação de intervalos executáveis existe? — pending (bloqueador)

Não existe artefato de classificação. O que existe: ELF com 2 segmentos R-X,
total 40.378.388 bytes em arquivo (correção do revisor 1, D2): LOAD idx2
(`.text` 3.392.676 + seção `il2cpp` 36.972.432 + `.plt` 9.184; vaddr
26.299.756, file_offset 26.283.372, file_size 40.374.292, flags 5) + LOAD idx6
(DT_INIT; file_offset 0x471c000, VA 0x4730000, file_size 4.096, 70 bytes
não-zero, nenhuma seção cobrindo o intervalo) — e 35.831 starts de método
mapeados, sem extensão de corpo e sem partição coberto/não-explicado. Nenhum intervalo foi classificado como
método / thunk / wrapper / invoker / método sem corpo / função nativa sem
metadata / não-explicado. Os 5 métodos piloto têm VA/file_offset/first-16-bytes
conferidos, mas `whole_body_extents_proven: false`.

## 4. Divergências e resíduos

1. **Nenhuma divergência numérica** entre T013, baseline T001 e bootstrap:
   todos os SHAs/bytes conferidos batem (APKs, 5 ELFs, metadata, data.unity3d,
   classes.dex). `entry_kinds` soma 201; 182+10+9=201.
2. **Doc T013 vs inventário:** o doc diz "76 foram classificadas por
   assinatura e 116 permanecem `unknown`" no recorte de 192, e "78 entradas
   com assinatura reconhecida, 123 `unknown`" no completo de 201 — consistente:
   as 9 entradas acrescentadas são as do datapack split, das quais 2
   classificadas (`AndroidManifest.xml` e `datapack.unity3d`) e 7 unknown
   (verificado neste trabalho a partir do JSON, não do texto do doc).
3. **Tokens redigidos:** a cópia local do `il2cpp_bootstrap.json` traz
   `token: <redacted>` nos pilot_targets (o `review_navigation_wave2.json`
   traz os 5 tokens em claro: `0x060054ef`, `0x060056fe`, `0x060056ff`,
   `0x06005708`, `0x06006081` — conferem com o `T022.json`). Nada a corrigir;
   só registrar que o bootstrap local não é a fonte dos tokens.
4. **Resíduo de contagem:** os 20 assets ofuscados somam 4.766.739 B
   (mín. 127.584, máx. 412.588); com `android-devices.db` (1.400.832 B) são
   21 entradas top-level em `assets/` no base.apk; a 22ª entrada top-level
   `assets/` no conjunto é `UnityServicesProjectConfiguration.json`
   (datapack idx 1, 3.433 B).
5. **Limitação do inventário:** membros identificados por (APK, índice);
   sem byte-offset de header local ZIP — `file_offset` deve ser re-derivado
   por item quando um filho precisar dele.

## 5. O que NÃO foi verificado

- Conteúdo de `metadata_methods.jsonl` e `assembly_csharp_methods.jsonl`
  (locais, fora do repo): não lidos, não re-hashed. Os SHAs completos deles
  não estão neste material (só os prefixos da base verificada); os filhos que
  deles dependem estão marcados como bloqueados até o arquivo entrar no repo
  ou o coordenador fornecer cópia verificada.
- Conteúdo/escopo do T008 (dependência do T013): `_index.json` traz só o
  shard pointer (`reports/recon/tasks/T008.json`); o shard não está no
  diretório de reconciliação. Se o T008 cobrir `classes.dex` ou execução
  Unity/Android, pode colidir com os filhos propostos — verificar antes de
  atribuir.
- Conteúdo interno dos 2 UnityFS, dos 20 assets ofuscados, de
  `resources.resource` / `sharedassets13.resource`: não abertos por ninguém.
- Estado do repo no GitHub além da base verificada entregue pelo coordenador
  (main rev 2389, PR #246 mergeada 2026-12-18 19:40:24Z): nenhuma chamada ao
  GitHub feita aqui.
- `methods.jsonl`: a ausência (404) foi reafirmada a partir da base do
  coordenador; este trabalhador não refez o teste (sem acesso ao repo e sem
  necessidade).

## 6. O que depende de T013/T008 serem reconciliados de fato

- O filho `T022/UNKNOWN/ZIP-123` é, na prática, o fechamento do aceite do
  próprio T013 ("todos os bytes/ocorrências do escopo físico classificados ou
  pendência explícita"); sem ele, o T013 segue pending e o T022 herda
  212.009.370 B não classificados + 1.349.553.288 B de UnityFS não abertos.
- Os filhos `T022/METHODS-JSONL` e `T022/UNKNOWN/NULLPTR-ALL` dependem de
  `metadata_methods.jsonl` / `assembly_csharp_methods.jsonl` estarem no repo
  (ou de cópia verificada fornecida pelo coordenador).
- O aceite final do T021 depende de T013/T008 reconciliados de fato; o do
  T023 depende de T021/T022; o do T024 depende de T023 — cadeia reafirmada,
  sem mudança.
- O pai T022 segue **pending** (veredito proposto em `result.json`): a
  reconciliação ancora os insumos (R5.1–R5.3 accept) mas não fecha os gaps
  (R6.b–R6.e pending; R6.a/R5.4 accept-partial; R5.5 pending).
