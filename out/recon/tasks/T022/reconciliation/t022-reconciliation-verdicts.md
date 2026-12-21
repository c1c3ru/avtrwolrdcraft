# Reconciliação do T022 — VEREDITOS ADJUDICADOS (para o usuário ver antes da proposta)

Base: main rev **2389** (índice, contagens 747/11/165/20/1, total 944), verificada por download fresco em 2026-12-20 23:06 e reconfirmada na verificação final. Sem deriva. Nenhuma escrita no GitHub em nenhuma etapa.

## Resumo: 28 itens adjudicados

| Grupo | accept | accept-partial | pending | Total |
|---|---|---|---|---|
| Piloto + 36.421 (A, rev. 1) | 2 | 0 | 0 | 2 |
| Metadata + intervalos (B, rev. 2) | 12 | 2 | 1 | 15 |
| T013 × T022 + gaps (C, rev. 1) | 3 | 2 | 6 | 11 |
| **Total** | **17** | **4** | **7** | **28** |

**Pai T022: pending** (aceite final depende de T021/T022 de fato; a reconciliação ancora os insumos mas não fecha os gaps).

## O que a PR #246 (T013) trouxe — e como afeta o T022

PR #246, "[T013] Completar inventário dos três APKs da baseline (#97)", mergeada 2026-12-18 19:40:24Z, 2 arquivos, 1 commit (head `a0315470e2`): `docs/T013_APK_MEMBER_INVENTORY.md` (modificado, +23) e `reports/recon/t013_apk_members_full.json` (adicionado, +2.137 linhas). **Nenhuma alteração de fila** — o T013 segue só com o pai pending (rev 2289), assim como o T008.

O que ela trouxe de fato: inventário físico completo dos 3 APKs da baseline 1.227 — **201/201 entradas ZIP** (182 base + 10 split ARM64 + 9 split UnityDataAssetPack), com SHA-256 do conteúdo descomprimido por entrada. Veredito adjudicado R5.2: **accept** (201/201; SHAs/bytes dos 3 APKs conferem com o T001; ressalva: o split UnityDataAssetPack de 1,5 GB não existe localmente — o SHA dele foi conferido registro-contra-registro, não por re-hash do payload).

Efeito sobre o T022: os dois insumos do T022 estão agora **ancorados no inventário físico** (R5.1, accept, re-hashado a partir dos payloads extraídos dos próprios APKs): `libil2cpp.so` = split ARM64 índice ZIP 2, 74.680.624 B, SHA `b63661fa…`; `global-metadata.dat` = base.apk índice ZIP 36, 16.072.324 B, SHA `1ea14cf5…`. Os 5 ELFs (95.076.360 B) e o 1 `il2cpp_metadata` conferem (R5.3, accept).

O que ela NÃO resolve: 123 das 201 entradas seguem `unknown` por assinatura externa (R5.4, accept-partial — ausência de código nos blobs não abertos não está provada: 20 assets ofuscados, `resources.resource` de 202 MB, 2 diretórios UnityFS fechados); o datapack (1.333.310.829 B) tem identidade provada, diretório interno não aberto (R5.5, pending). O universo de código nativo é maior que o par do T022: 4 ELFs fora dele (`lib_burst_generated.so`, `libunity.so`, `libpairipcore.so`, `libmain.so`) + `classes.dex` (1.996.756 B) como universo Java/Kotlin separado.

## Veredictos adjudicados — piloto e 36.421 (trabalhador A, revisor 1: 97 checks, 97 PASS)

| Item | Veredito | Motivo principal |
|---|---|---|
| R1 — Piloto (5 joins) | **accept** | 5 joins re-derivados do zero (token → RID → MethodDef → owner → slot RELA → VA → file_offset → 16 bytes): 0 divergências contra `review_navigation_wave2.json` e o censo. Módulo codegen re-derivado como candidato único, idêntico ao bootstrap. |
| R2 — Recount 36.421 | **accept** | Comparação linha a linha, 14 campos: 36.421 total / 35.831 não-nulos / 590 nulos / 35.831 VAs únicos / 0 duplicados; RIDs densos 1..36.421; 0 fora do LOAD executável; 0 desalinhados. Todos os slots leem qword `0x0` no arquivo — o ponteiro vem do addend da RELA `R_AARCH64_RELATIVE`; os 590 nulos são exatamente os slots sem RELA (89 genéricos). |

Divergência D1 (média, sem efeito no veredito): o `result.json` do trabalhador A afirma 14 campos comparados, mas o `worker_a.py` compara 10 (faltam `flags`, `implementation_flags`, `slot`, `generic_container_index`). O revisor fechou a lacuna com comparação própria de 14 campos: 0 divergências.

## Veredictos adjudicados — metadata e intervalos (trabalhador B, revisor 2: 172 checks, 0 FAIL)

| Item | Veredito | Motivo principal |
|---|---|---|
| R3.1 — Recount do universo | **accept** | 120.743 entradas, mdi contíguo 0..120742. |
| R3.2 — Por imagem (96) | **accept** | 92 imagens com métodos; 4 com tipos mas zero métodos (UnityEngine, Tilemap, Grid, SpriteShape). |
| R3.3 — Nulos vs não-nulos | **accept** | 110.407 ponteiros distintos, 10.336 nulos. |
| R3.4 — Unicidade / aliases | **accept** | 0 duplicados — nenhum alias/corpo compartilhado por ponteiro. |
| R3.5 — Cross-check Assembly-CSharp | **accept** | 36.421 com 0 mismatches de campo; 35.831/35.831 resolvidos via `.rela.dyn`. |
| R3.6 — As outras 84.322 | **accept** | Métodos ordinários das outras 91 imagens. |
| R3.7 — Wrappers/invokers/thunks | **accept-partial** | Não existe `invokerIndex` na definição v31 — wrappers/invokers não distinguíveis por metadata. |
| R3.8 — Tabela v31 crua | **accept-partial** | Token/tiling/paramcount/slot 0 mismatches. **Correção de claim:** os "137 mismatches de flags" são artefato de largura (u32 raw vs u16 do JSONL — comparação u16 dá 0); os bits altos (136 × `0x30000` + 1 × `0x1000000`) são reais. Coluna [3]: 293 linhas variantes (292 valores distintos) seguem sem explicação. |
| R4.a — LOADs executáveis | **accept** | 2 exec LOADs medidos do ELF (idx2 `0x1914d6c..0x3f95d80`, idx6 `0x4730000..0x4731000` = DT_INIT). |
| R4.b — Cobertura | **accept** | 110.407/110.407 dentro de exec LOAD; file_offset re-derivado 110.407/110.407. |
| R4.c1 — Bloco não-token 6.389/6.390 | **accept** | **As duas não-reproduções NÃO se sustentam — elevadas de pending para accept.** O bloco EXISTE: reproduzido exatamente na tabela de usos de metadata (`.got` → `.data`, com `.rela.dyn` aplicado): **6.390 entradas não-token consecutivas em `0x42e55f8..0x42f1da8`**, histograma idêntico ao doc-fonte. O trabalhador B procurou nos universos errados (tabela de métodos, `.dynsym`). A discrepância 6389/6390 é off-by-one do próprio documento-fonte (o intervalo escrito termina um slot antes do bloco real). O que continua unknown é só a natureza/decodificador do bloco. |
| R4.c2 — "2.404" do T024 | **accept** | **Explicado:** 2.404 = funções `.eh_frame` sem metadata que contêm ≥1 call site direto a uma das 91 APIs de reflexão (7.503 sites), re-derivado exatamente de `reflection_call_sites.jsonl` do filho T024/REFLECTION. Correção adicional: o censo global em starts **distintos** é **132.470** (76.165 il2cpp + 56.305 `.text`), não 132.471/56.306 — o trabalhador contou registros e duplicou a FDE de range 0 em `0x1b55b34`. |
| R4.c3 — `.eh_frame` / hdr | **accept** | 242.878 FDEs, confere exatamente com o readelf; todos os 110.407 vaddrs de metadata SÃO starts de FDE; 132.470 starts de FDE sem entrada de metadata (76.165 il2cpp + 56.305 `.text`); cobertura FDE 99,96% (40.362.912/40.378.388 B); não cobertos 15.476 B = .plt + stub DT_INIT + gaps. |
| R4.c4 — Hipótese `.dynsym` p/ 6.389 | **accept** | 1.568 FUNCs distintos; nenhuma contagem é 6.389/6.390; todos têm FDE; nenhum vaddr de metadata tem símbolo `.dynsym`. |
| R4.d — Saídas declaradas ausentes | **pending** | `methods.jsonl` + classificação de intervalos executáveis continuam ausentes — os universos medidos aqui são os insumos para construí-las. |

## Veredictos adjudicados — T013 × T022 e gaps (trabalhador C, revisor 1)

| Item | Veredito | Motivo principal |
|---|---|---|
| R5.1 — Insumos ancorados | **accept** | Ver acima (re-hash a partir dos APKs). |
| R5.2 — 3 APKs inventariados | **accept** | 201/201; ressalva do datapack (sem re-hash local). |
| R5.3 — 5 ELFs + 1 metadata | **accept** | SHAs conferem; total ELF 95.076.360 B. |
| R5.4 — 123 unknown | **accept-partial** | 0 `.so`/`.dll` por nome/caminho; 5 grupos de `duplicate_payloads` triviais; ausência de código nos blobs não abertos não provada. |
| R5.5 — Datapack | **pending** | Identidade provada, diretório interno não aberto; relação com código nem provada nem refutada (idem `data.unity3d`). |
| R6.a — Universo ≠ `.dynsym` | **accept-partial** | O join não usa `.dynsym` como universo (MethodDef + RELA + LOAD), mas "funções nativas sem metadata" seguem não indexadas. |
| R6.b — Aliases/métricas | **pending** | Em Assembly-CSharp nenhuma inflação demonstrada, mas não existe `methods.jsonl` para auditar, body extents UNKNOWN, outras 95 imagens sem dedupe de starts. |
| R6.c — Filhos unknown | **pending (bloqueador)** | Zero filhos unknown existem (`unknown_ids: []`); regiões não explicadas documentadas: 10.336 nulos, body extents desconhecidos, 123 ZIP unknown, 2 UnityFS fechados, 4 ELFs não examinados. |
| R6.d — `methods.jsonl` | **pending (bloqueador)** | 404 no repo; só existem os `.jsonl` locais, fora do repo. |
| R6.e — Classificação de intervalos | **pending (bloqueador)** | Nenhuma classificação existe; R-X com 35.831 starts mapeados e nenhuma partição coberto/não-explicado. |

## Filhos bounded propostos — adjudicados pelo revisor 1

| Filho proposto | Decisão | Nota |
|---|---|---|
| T022/UNKNOWN/ZIP-123 | **APROVAR COM AJUSTES** | Triar as 123 unknown (212.009.370 B), abrir os 2 UnityFS; incluir `META-INF/com.android.games.engine.build_fingerprint` e `assets/bin/Data/boot.config` (omitidos na composição do trabalhador C); manter gate de ler o shard T008 antes de atribuir. |
| T022/UNKNOWN/EXEC-INTERVALS | **APROVAR COM CORREÇÃO DE ESCOPO** | R-X = **40.378.388 B / 2 LOADs**, não 40.374.292 (divergência D2, média): o 2º LOAD (file 0x471c000, VA 0x4730000, 4.096 B) tem 70 bytes não-zero com aparência de código AArch64 e nenhuma seção cobrindo o intervalo. Fechamento bloqueado até `assembly_csharp_methods.jsonl` entrar no repo. |
| T022/UNKNOWN/NULLPTR-ALL | **APROVAR COMO PROPOSTO** | Classificar os 10.336 nulos; bloqueio confirmado (`metadata_methods.jsonl` só local). |
| T022/UNKNOWN/NATIVE-NONMETA | **APROVAR COMO PROPOSTO** | Inventariar funções nativas sem metadata nos 5 ELFs (+ fronteira do `classes.dex`); gate T008 correto. |
| T022/METHODS-JSONL | **APROVAR COMO PROPOSTO** | Gerar o `methods.jsonl` canônico com dedupe por VA + aliases; bloqueado até os dois `.jsonl` locais entrarem no repo. |
| T022/REVIEW/T013-X | **APROVAR COMO PROPOSTO** | Revisão independente do cruzamento R5; não redundante (valor distintivo: re-hash do payload do datapack). |

Nenhum filho duplica escopo conhecido de T008/T013. O filho ZIP-123 é, na prática, o fechamento do aceite do próprio T013; sem ele, o T013 segue pending e o T022 herda 212.009.370 B não classificados + 1.349.553.288 B de UnityFS não abertos.

## Divergências registradas (todas, por severidade)

- **R2-D1 (média):** worker A comparou 10 campos/linha, não 14 — lacuna fechada pelo revisor (0 divergências). Veredito mantido.
- **R2-D2 (média):** R-X = 40.378.388 B / 2 LOADs, não 40.374.292 — escopo do filho EXEC-INTERVALS corrigido.
- **R2-D3 (média):** "137 mismatches de flags" = artefato de largura u32 vs u16; comparação u16 dá 0; bits altos reais.
- **R2-D1 (material, inverte conclusão):** bloco 6.390 EXISTE na tabela de usos de metadata — o trabalhador B procurou no universo errado.
- **R2-D2 (menor):** censo FDE em starts distintos = 132.470, não 132.471 (FDE duplicada de range 0 contada 2×).
- **R1-D3 (baixa):** composição por extensão dos unknown soma 111, não 112 (`stamp-cert-sha256` contado 2×; faltam build_fingerprint e boot.config).
- **R1-D4 (baixa):** pares de header 31..39 não são header (v31 tem 31 pares).
- **R1-D5 (baixa):** baseline T001 não traz sha256 para **3** membros (data.unity3d, datapack.unity3d **e** classes.dex), não 2.
- **R2-D4 (baixa):** rótulo `name_is_accessor_add_remove` (24.288) conta na verdade `get_`/`set_`/`add_`/`remove_`.
- **R2-D5 (baixa):** total do doc-fonte 66.844 vs 66.846 medido (ruído de 2–3 entradas).
- **R2-D6 (baixa):** `census_r4.json:eh_frame` conta registros, não starts distintos, sem sinalizar — origem do off-by-one.
- **R2-D7 (baixa):** `attributeTypes` 18.479 confirmado por casamento por imagem (o global ingênuo dá 78.620).

## Não verificado / resíduos

- Semântica e tamanho de corpo de qualquer método; identificação individual dos 76.165 FDEs sem metadata (onde vivem instanciações genéricas/wrappers/thunks — precisa de Cpp2IL ou `.symtab`, ausentes); tipos das 4 imagens zero-método além do header; decode do stub DT_INIT; conteúdo do 2º LOAD R-X além da constatação (70 bytes não-zero).
- `metadata_methods.jsonl` (120.743 linhas) e `assembly_csharp_methods.jsonl` (36.421 linhas) seguem só locais, 404 no repo — **o bloqueador dominante do projeto**. Dois dos 6 filhos propostos (NULLPTR-ALL, METHODS-JSONL) e o fechamento de EXEC-INTERVALS dependem deles entrarem no repo. Destino dos `.jsonl` grandes segue indeciso (split, LFS ou fora do repo — mesma pendência da Onda A do T021).
- Payload do datapack APK (1,5 GB, ausente localmente); escopo do T008 (só o ponteiro do shard neste material).
- Cadeia reafirmada: T021 depende de T013/T008; T023 de T021/T022; T024 de T023.

## O que falta (após a confirmação do usuário)

**Proposta de fila NÃO montada, por regra permanente (Cícero, 19/12 10:15).** Após ele ver os veredictos e confirmar, os próximos passos são, nesta ordem: (1) montar a proposta de fila com os 6 filhos bounded adjudicados (e os registros a atualizar) + verificação independente; (2) envio (etapa separada, com autorização própria). Decisão de destino dos `.jsonl` locais (split/LFS/fora do repo) é dele — bloqueia 3 dos 6 filhos.
