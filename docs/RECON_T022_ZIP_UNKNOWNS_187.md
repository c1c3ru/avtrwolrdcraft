# T022/UNKNOWN/ZIP-123: as 123 entradas `unknown` do T013, triadas (#187)

`out/recon/tasks/T022/UNKNOWN/ZIP-123/triage.jsonl`: uma linha por entrada
`unknown` do inventário T013, com APK, índice, caminho, tamanho, SHA-256,
primeiros bytes, entropia e o veredito. `unityfs_members.jsonl` lista membro
a membro os dois arquivos UnityFS. Gerado por
`tools/recon_t022_zip_unknowns.py`.

## Como cada entrada é julgada

Cada entrada é lida inteira e o SHA-256 é conferido contra o inventário.
- **`no_code`**: só quando o conteúdo inteiro é lido como um formato
  conhecido e não executável. A evidência fica na linha, por exemplo:
  - os blocos do XML binário cobrem o arquivo;
  - o protobuf é percorrido até o fim;
  - o SQLite passa no `integrity_check`;
  - o tamanho DER do PKCS#7 cobre o arquivo;
  - os bancos FSB5 se encadeiam até o último byte.
- **`unknown`**: quando nenhum formato cobre o arquivo, ou quando o arquivo
  começa com uma magia executável (ELF, DEX, PE, Mach-O). A linha guarda o
  motivo.

Nenhum veredito `no_code` vem só da assinatura externa do ZIP.

## Insumos

Os três APKs do T001 são conferidos por tamanho e SHA-256. O
`split_UnityDataAssetPack.apk` (1.537.516.203 bytes) vem do Git LFS do
próprio repositório (`git lfs pull --include apk/split_UnityDataAssetPack.apk`).
Sem ele o teste fixado é pulado.

## Resultado

| Contagem | Agora | Proposta |
|---|---:|---:|
| entradas | 123 | 123 |
| bytes | 212.009.370 | 212.009.370 |
| UnityFS listados | 2 | 2 |

**103 sem código** (207.242.631 bytes) + **20 unknown** (4.766.739 bytes) = 123.

| Formato (sem código) | Entradas |
|---|---:|
| XML binário Android | 36 |
| texto chave=valor (`.properties`, `boot.config`) | 18 |
| versão em texto (`META-INF/*.version`) | 18 |
| metadados Kotlin (protobuf) | 7 |
| recursos gerenciados do IL2CPP (`*-resources.dat`) | 4 |
| JSON | 3 |
| 32 bytes sem estrutura (`stamp-cert-sha256`) | 3 |
| manifesto e arquivo de assinatura JAR | 4 |
| assinatura PKCS#7 | 2 |
| protobuf (`res/raw`) | 2 |
| SQLite (`android-devices.db`, 1 tabela com 37.824 linhas) | 1 |
| arquivo serializado Unity (`unity default resources`, 85 objetos) | 1 |
| bancos de áudio FSB5 (`resources.resource`, 2.781 bancos) | 1 |
| vídeo MP4 (`sharedassets13.resource`) | 1 |
| texto de uma linha (`build_fingerprint`) e UUID (`unity_app_guid`) | 2 |

As duas entradas obrigatórias, `build_fingerprint` e `boot.config`, estão no
arquivo como texto, sem código.

O `unity default resources` tem 6 objetos Shader, que guardam programas de
GPU e não código de CPU. Os 16 MonoScript só nomeiam um script e não têm
bytecode.

### Os 20 unknown

São os 20 arquivos `assets/<nome-ofuscado>` do base.apk. Todos começam com
`\0IAP`, versão 2, e o resto tem entropia perto de 7,85 bits por byte.
Nenhum formato legível cobre o conteúdo. Alguns pares têm os mesmos 32 bytes
depois do cabeçalho. São candidatos a conteúdo cifrado ou código empacotado,
e não foram abertos.

## UnityFS

| Arquivo | Versão Unity | Blocos (LZ4HC) | Bytes descomprimidos | Membros |
|---|---|---:|---:|---:|
| data.unity3d (base.apk) | 2022.3.70f1 | 516 | 67.544.841 | 5 |
| datapack.unity3d (split) | 2022.3.70f1 | 24.840 | 3.255.750.840 | 737 |

O data.unity3d tem `globalgamemanagers`, `globalgamemanagers.assets`,
`sharedassets0.assets`, `level0` e `Resources/unity_builtin_extra`. O
datapack.unity3d tem 254 `.assets`, 230 `.resS` e 253 membros sem extensão
(cenas `levelN` e afins). Todos os membros cabem dentro do bundle
descomprimido. O conteúdo dos membros não foi lido.

## Limites

Não certifica o conteúdo semântico de nenhum bundle ou asset, a execução
Unity/Android, o aceite do T013 nem o pai T022. Evidência STATIC,
`game_executed=false`. A fila não foi alterada e a tarefa segue `pending`
até a revisão independente.

## Conferência

```
python3 tools/recon_t022_zip_unknowns.py --check
python3 -m pytest -q tools/test_recon_t022_zip_unknowns.py
```
