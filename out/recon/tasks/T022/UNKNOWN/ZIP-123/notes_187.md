# T022/UNKNOWN/ZIP-123: as 123 entradas `unknown` do T013, triadas (#187)

Cada entrada foi aberta e lida pela estrutura do conteúdo (`tools/recon_t022_zip_unknowns.py`), nunca só pela assinatura externa do ZIP.

## Contagens da proposta

| Contagem | Agora | Proposta |
|---|---:|---:|
| unknown_entries | 123 | 123 |
| unknown_bytes | 212009370 | 212009370 |
| unityfs_listed | 2 | 2 |

Sem código: **103**; unknown: **20**; soma = 123. Bytes: {'no_code': 207242631, 'unknown': 4766739}.

## Sem código, por formato

| Formato | Entradas |
|---|---:|
| XML binário Android (`android_binary_xml`) | 36 |
| bancos de áudio FSB5 (`fsb5_audio_banks`) | 1 |
| recursos gerenciados do IL2CPP (`il2cpp_managed_resources`) | 4 |
| manifesto JAR (`jar_manifest`) | 2 |
| arquivo de assinatura JAR (`jar_signature_file`) | 2 |
| JSON (`json`) | 3 |
| metadados Kotlin (protobuf) (`kotlin_builtins_protobuf`) | 7 |
| vídeo MP4 (`mp4`) | 1 |
| assinatura PKCS#7 (`pkcs7_signed_data`) | 2 |
| protobuf (`protobuf`) | 2 |
| 32 bytes sem estrutura (resumo) (`raw_32_bytes`) | 3 |
| SQLite (`sqlite3`) | 1 |
| texto chave=valor (`text_key_value`) | 18 |
| texto de uma linha (`text_single_line`) | 1 |
| UUID em texto (`text_uuid`) | 1 |
| versão em texto (`text_version`) | 18 |
| arquivo serializado Unity (`unity_serialized_file`) | 1 |

## UnityFS

| Arquivo | Versão Unity | Blocos | Membros |
|---|---|---:|---:|
| assets/bin/Data/data.unity3d | 2022.3.70f1 | 516 | 5 |
| assets/bin/Data/datapack.unity3d | 2022.3.70f1 | 24840 | 737 |

## Limites

Não certifica o conteúdo semântico de nenhum bundle ou asset, execução Unity/Android, o aceite do T013 nem o pai T022. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão independente.
