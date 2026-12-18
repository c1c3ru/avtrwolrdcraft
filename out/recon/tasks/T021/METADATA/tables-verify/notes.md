# T021/METADATA/tables-verify — notas de execução (Trabalhador B)

**Veredito proposto: accept.** Zero divergências. Todas as contagens do
bootstrap re-derivadas dos bytes; o `metadata_methods.jsonl` regenerado é
byte-idêntico ao registrado (SHA confere exatamente).

## O que foi verificado e como

Script próprio, Python stdlib apenas: `tables_verify.py` v1.1
(SHA `0f3d2bed08ce8c6fc93218ff8beeb6b3f302e409414ac53ee4050f8fc5db670f`,
registrado como `collector_sha256` nos artefatos). Nenhum código do repo
foi executado. Insumos extraídos dos APKs da main, rota
raw.githubusercontent.com, um arquivo por vez:

| Insumo | SHA-256 medido | Registrado | Resultado |
|---|---|---|---|
| `apk/base.apk` (28.991.662 B) | `c7edf76f…77ca07` | `c7edf76f…77ca07` | confere |
| `apk/split_config.arm64_v8a.apk` (28.984.016 B) | `5c304f88…cdc71d5` | (sem SHA registrado para o APK) | — |
| `global-metadata.dat` extraído (16.072.324 B, CRC `6beb8e2d`) | `1ea14cf5…467bc6` | `1ea14cf5…467bc6` | confere |
| `libil2cpp.so` extraído (74.680.624 B, CRC `a8245777`) | `b63661fa…1643d728` | `b63661fa…1643d728` | confere |
| `reports/recon/il2cpp_bootstrap.json` (56.727 B) | `6668aaef…ffa1dd9c` | `6668aaef…ffa1dd9c` | confere |
| `tools/recon_il2cpp.py` (27.276 B, só leitura) | `5b07fad8…12a0bb73` | `5b07fad8…12a0bb73` | confere |
| `tools/recon_il2cpp_pair.py` (2.033 B, só leitura) | `b2395fd1…569a2` | `b2395fd1…569a2` | confere |

## Tabelas re-derivadas (bytes / stride, não copiadas)

Magic `0xfab11baf`, versão `31`, lidos dos bytes extraídos. Para cada tabela,
duas rotas independentes concordam: (a) a segunda palavra do par do
cabeçalho é o tamanho da região em bytes, divisível pelo stride;
(b) o tamanho da região medido por offsets ordenados (próximo offset −
este offset) é o mesmo valor.

| Tabela | Offset | Bytes | Stride | Contagem re-derivada | Bootstrap | Resultado |
|---|---|---|---|---|---|---|
| strings | 760908 | 2305256 | 1 | 2305256 | 2305256 | confere |
| methods | 3467856 | 4346748 | 36 | 120743 | 120743 | confere |
| types | 13383856 | 1483592 | 88 | 16859 | 16859 | confere |
| images | 14867448 | 3840 | 40 | 96 | 96 | confere |

- Stride 36 dos métodos confirmado empiricamente: a linha do método
  21741 lida com stride 36 reproduz o alvo piloto do bootstrap
  (`OnClick`, tipo 3720 `Game.Home.HomePlayButton`, token `0x060054ee`,
  flags 196, slot 5, 0 parâmetros); com stride 60 o token não confere.
- Tipo 3720 e imagem 0 (`Assembly-CSharp.dll`, type_start 0,
  type_count 6305) conferem com o bootstrap.
- Módulo codegen confere: module_vaddr 66899728, name_vaddr 11819010,
  method_count 36421, method_pointers_vaddr 69730912.

## Índices regenerados

- `assembly_csharp_methods.jsonl`: 36.421 linhas, SHA
  `30dbb43d44e8e984d1382c3afd6511c8ff09ecca99b1f78ec88896ad59da13d8`.
  Contagens conferem com o bootstrap (36.421 métodos; 35.831 ponteiros
  não-nulos; 590 nulos; 35.831 inícios distintos). A linha do método
  piloto 21741 é idêntica ao `pilot_targets[0]` do bootstrap em todos os
  campos. Esquema = `recon_il2cpp.run()` (inclui `body_extent`,
  `semantic_status`, `mapping_status`); o `recon_il2cpp_pair.py` gera o
  mesmo arquivo sem esses três campos — a escolha do esquema `run()` está
  registrada aqui porque o bootstrap (gerado por `run()`) é o alvo.
- `metadata_methods.jsonl`: 120.743 linhas, 96 imagens indexadas,
  10.336 ponteiros nulos, SHA
  `7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb` —
  **idêntico ao SHA registrado**. O SHA era um alvo de reconciliação, não
  um insumo assumido; a regeneração independente o reproduziu byte a byte.

## Adaptação F6 registrada

`recon_il2cpp.py` lê `assets/*.apk` (404 na main); os insumos reais são
`apk/base.apk` e `apk/split_config.arm64_v8a.apk` (membros
`assets/bin/Data/Managed/Metadata/global-metadata.dat` e
`lib/arm64-v8a/libil2cpp.so`, mesmos SHAs). A regeneração usou os
caminhos `apk/*`. O caminho `out/recon/il2cpp/` continua ausente e NÃO
foi recriado — os índices vivem sob
`out/recon/tasks/T021/METADATA/tables-verify/` (aqui, no diretório de
trabalho local).

## Dependência T021/PAIR/paths — verificada por mim (HTTP vivo na main)

- 200: `apk/base.apk`, `apk/split_config.arm64_v8a.apk`,
  `il2cpp_in/libil2cpp.so`.
- 404: `out/recon/il2cpp/global-metadata.dat`,
  `out/recon/il2cpp/metadata_methods.jsonl`,
  `out/recon/il2cpp/assembly_csharp_methods.jsonl`,
  `out/recon/il2cpp/pilot_disassembly.json`, `assets/base.apk`,
  `assets/split_config.arm64_v8a.apk`, `il2cpp_in/global-metadata.dat`.

## Observações (não são divergências)

1. **Par extra no cabeçalho v31 (pos 152):** o cabeçalho deste arquivo tem
   31 pares (256 bytes), não os 33 do layout clássico v29: há um par a
   mais entre `interfaceOffsets` e `typeDefinitions` (offset 13232912,
   150944 bytes = 18.868 pares de 8 bytes). Primeiros componentes são
   índices de definição de método (1.427 distintos, todos < 120743);
   segundos componentes são inteiros pequenos (4..~118, moda 4/5/6).
   Identidade NÃO estabelecida; hipótese testada e rejeitada: métodos
   genéricos por `genericContainerIndex` (só 1.840 métodos). Nenhum
   impacto nas 4 tabelas nem nos índices. Registrado em
   `tables_verification.json` (`header_layout_observations`).
2. **Segunda palavra do par do cabeçalho = tamanho da região em bytes**
   (não contagem de elementos) nas 4 tabelas verificadas — confirmado
   por offsets ordenados. É a leitura que o próprio `recon_il2cpp.py`
   faz (`size // stride`); a re-derivação confirma que ela reproduz o
   bootstrap exatamente.
3. **Cauda do cabeçalho:** após `attributeTypes` há 3 pares (232 e 240
   vazios; 248 com 7.940 bytes até o EOF), não os 5 do layout clássico.
   Identidades não estabelecidas; sem impacto neste filho.
4. **4 imagens com tipos mas zero métodos:** `UnityEngine.dll` (1 tipo),
   `UnityEngine.TilemapModule.dll` (3), `UnityEngine.GridModule.dll` (2),
   `UnityEngine.SpriteShapeModule.dll` (2) — por isso o índice tem 92
   nomes distintos de imagem apesar de 96 imagens indexadas. É
   propriedade dos dados, reproduzida byte a byte (SHA confere).
5. **Correção do meu próprio script durante a execução (v1.0 → v1.1):**
   a v1.0 comparava a segunda palavra do cabeçalho como contagem de
   elementos e usava o mapa de rótulos clássico (33 pares), gerando 3
   "divergências" falsas. O dump bruto do cabeçalho mostrou o erro: a
   segunda palavra é bytes da região e o layout real tem 31 pares. A
   v1.1 corrige o mapa e a comparação; a re-execução regenerou os
   mesmos JSONL (SHAs idênticos) e zerou as divergências. A v1.0 não
   deixou artefato: só a v1.1 está registrada como geradora.

## Arquivos produzidos

- `tables_verify.py` (script gerador, v1.1)
- `tables_verification.json` (verificação completa: pares do cabeçalho,
  regiões, checagens de stride, spot checks, proveniência)
- `assembly_csharp_methods.jsonl` (36.421 linhas)
- `metadata_methods.jsonl` (120.743 linhas)
- `result.json`
- `notes.md` (este arquivo)

## Pendências

Nenhuma. O filho é executável por inteiro com insumos do repo e foi
executado por inteiro. Fica para o coordenador: a identidade da tabela
do par 152 do cabeçalho (observação 1) e a detecção de versão Unity
são de outros filhos (T021/UNITY/version); nada aqui depende delas.
