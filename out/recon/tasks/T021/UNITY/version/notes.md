# T021/UNITY/version — notas de execução (Trabalhador D, Onda A)

## Veredito proposto: accept

**A versão Unity é 2022.3.70f1 (changeset a70afc22862c) — PROVADA a partir dos
insumos do repo**, por evidência convergente em 7 artefatos independentes.
O valor `2022.3.70` da flag `--force-unity-version` na matriz T004 é
**justificado** pelos bytes; a matriz em si não registra de onde o valor
veio (lacuna de documentação — ver D-05). O unknown
`T021/unity_version_unknown` é fechado por este filho.

## O que foi verificado e como

Scripts próprios, Python stdlib apenas, em `work/scripts/`:
`scan_unity_version_d.py`, `deep_dive_unity_version_d.py`,
`deep_dive2_unity_version_d.py`, `parse_splits0_d.py`,
`build_unity_version_report_d.py`. Nenhum código do repo foi executado ou
importado. Nenhuma escrita no GitHub. Nada foi lido/executado dentro de
`~/workspace/avtrwolrdcraft`.

Insumos com SHAs verificados em runtime (todos conferem):
`libil2cpp.so` b63661fa…, `base.apk` c7edf76f…, `split_config.arm64_v8a.apk`
5c304f88…, `global-metadata.dat` 1ea14cf5…, `il2cpp_bootstrap.json`
6668aaef…, `tool_capability_matrix.json` 26c4259b….

### Sinais encontrados (todos com proveniência byte-level no relatório)

| # | Sinal | Onde (offset exato) |
|---|-------|---------------------|
| SIG-01 | Nota ELF `.note.unity`: desc `2022.3.70f1_a70afc22862c`, nome `Unity Technologies`, tipo 1 | `libunity.so`, seção em `0x1177b75`, campo desc em `0x1177b95` |
| SIG-02 | `2022.3.70f1 (a70afc22862c)` | `libunity.so` `.rodata` `0xdb71f` |
| SIG-03 | `2022.3.70f1` | `libunity.so` `.rodata` `0x10bfea` |
| SIG-04 | `2022.3.70f1_a70afc22862c` | `libunity.so` `.rodata` `0x1245eb` |
| SIG-05 | `2022.3.70f1_a70afc22862` (23 chars, truncada) | `libunity.so`, gap sem seção em `0x126c0d1` |
| SIG-06 | 26× `2022.3.70f1` em caminhos `/Applications/Unity/Hub/Editor/2022.3.70f1/...` | `libil2cpp.so` `.rodata`, `0xb342ad`–`0xb55725` (lista completa no relatório) |
| SIG-07 | `2022.3.70f1_a70afc22862c` | `libmain.so` `0x1399` |
| SIG-08 | UnityFS header, campo unityRevision `2022.3.70f1` em offset 18 (formato v8; `total size` = tamanho do membro, confirmando o parse) | `base.apk :: data.unity3d` |
| SIG-09 | +5 ocorrências interiores em `data.unity3d` | offsets `0x819`, `0x2c13a`, `0xefc9d8`, `0xf432db`, `0xf7d4fe` |
| SIG-10 | Fingerprint `2022.3.70f1;IL2CPP;Release;StripEngineCode:1;OptimizedFramePacing:1;` | `base.apk :: META-INF/com.android.games.engine.build_fingerprint` |
| SIG-11 | String dex `2022.3.70f1` | `base.apk :: classes.dex` `0x1525fa` |
| SIG-12 | Metadata header: magic `0xfab11baf`, version `31` | `global-metadata.dat` extraído, offset 0/4 |
| SIG-13 | `TypeTreeGenerator("2022.3.70f1")` em 6 ferramentas | `tools/*.py` (mb_dump.py:7 verificado byte-idêntico no HEAD vivo) |
| SIG-14 | URL `docs.unity3d.com/2022.3/` | `tools/recon_t026_scheduler.py:98` (só a linha 2022.3) |

Verificação adicional: varredura UTF-16LE de versão em ambos os `.so` = 0;
`lib_burst_generated.so` e `libpairipcore.so` = 0 ocorrências;
`base.apk` não contém `libunity.so` (listagem completa de membros);
`baseline.json` (baixado no HEAD vivo, SHA conferido) = 0 ocorrências de
`2022.3`; `MASTER_PLAN.md` (idem, SHA conferido) = 0 ocorrências de `2022`;
bootstrap = 0 ocorrências de `2022.3`/`unity_version`, `tool_paths.Cpp2IL`
nulo. Amostra DiffableCs (`RTAStoreTester.cs`, baixada no HEAD vivo, SHA
confere com o evidence_ref da fila viva) = sem cabeçalho e sem string de
versão (o formato diffable-cs não emite cabeçalho).

### Re-derivação da alegação do trabalhador C

O trabalhador C reportou "Unity 2022.3.70f1, metadados v31 (versão lida dos
bytes de `.rodata`, 25+ ocorrências da string)". **Re-derivado
independentemente, não copiado:** exatamente **26** ocorrências de
`2022.3.70f1` em `.rodata` de `libil2cpp.so` (todas em caminhos de build
`/Applications/Unity/Hub/Editor/2022.3.70f1/...`) e magic `0xfab11baf` +
version `31` lidos dos bytes do header da metadata. Consistente — sem
divergência.

## Divergências encontradas

- **D-01 — `2022.3.64f1` em `unity default resources` (offset `0x30`):** único
  sinal divergente. Asset serializado sob um patch anterior da mesma linha
  LTS 2022.3 (provável upgrade .64f1 → .70f1 sem regenerar o arquivo). Não
  identifica a versão do build entregue — os binários de runtime definem
  essa versão, e todos dizem 2022.3.70f1.
- **D-02 — `2018.3.0a1` (1×) em `.rodata` de `libunity.so` (`0xfdb37`):**
  string legada isolada, cercada de strings de serialização; papel não
  determinado a partir dos bytes.
- **D-03 — F7 estendido:** baseline/MASTER_PLAN/bootstrap continuam com
  zero, mas os binários e 6 ferramentas no HEAD vivo contêm a versão. O
  escopo do F7 (fontes de ferramentas + baseline) não é contrariado; a
  detecção vem dos binários.
- **D-04 — alegação do trabalhador C re-derivada:** 26 ocorrências exatas
  (ver acima).
- **D-05 — flag T004:** valor provado correto; proveniência dentro da
  matriz continua sem registro (a matriz tem 1 ocorrência, só no
  `command_example` do Cpp2IL, sem campo de origem). Também distinguido:
  `Unity Editor 6000.6.6f1` é o editor do PC do usuário e `Cpp2IL
  2022.1.0-pre-release.21` é a versão da ferramenta — nenhum dos dois é a
  versão do jogo.

Não-sinais explicados no relatório (NS-01–NS-10): `5.x.x` (placeholder
legado do header UnityFS), `2017.3` (limiar numa mensagem de erro do
Crunch), `2022.3/staging` (fragmento de caminho), `2000.0`/`22000.0`
(faixas de parâmetros de áudio).

## Pendente (documentado, não bloqueia o veredito)

- **P-01:** listagem viva de `apk/` e de `out/cpp2il/` bloqueada — a API do
  GitHub retornou HTTP 403 `API rate limit exceeded`; hard stop, sem
  retentativa. Snapshot de repo-tree em `5b583264` (truncado) lista só 3
  APKs (`base.apk`, `split_config.arm64_v8a.apk`,
  `split_UnityDataAssetPack.apk`).
- **P-02:** `split_UnityDataAssetPack.apk` é só um ponteiro Git LFS (135 B,
  objeto real de 1.537.516.203 B fora do repo); o header de
  `datapack.unity3d` não foi verificado e não é afirmado.
- **P-03/P-04:** papel de `2018.3.0a1` e da cópia truncada em `0x126c0d1`
  não determinado (sem desassembly).
- **P-05:** só 1 arquivo DiffableCs amostrado para cabeçalhos.
- **P-06:** layout campo a campo do header de `unity default resources`
  parcialmente derivado (só versão 22 em offset 8 e file size em offset 28
  identificados com certeza).

## Artefatos

- `unity_version_report.json` — relatório (14 sinais, 10 não-sinais, 5
  divergências, investigação da flag, 6 pendências).
- `result.json` — veredito proposto: **accept**.
- `scan_raw.json`, `deep_dive.json`, `deep_dive2.json` — varreduras brutas.
- `extracted/libunity.so` — cópia local de trabalho do membro do split.
- `downloaded_baseline.json`, `downloaded_master_plan.md`,
  `downloaded_split_UnityDataAssetPack.apk`, `downloaded_RTAStoreTester.cs`,
  `downloaded_mb_dump.py` — evidência baixada via raw no HEAD `fe652d28`
  (um arquivo por vez, com pausa; SHAs verificados onde havia referência).
