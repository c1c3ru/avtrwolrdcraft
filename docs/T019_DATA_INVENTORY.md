# T019 · Configuração, localização e save (#97)

Este índice reúne fontes **já versionadas**, com SHA-256, escopo e denominadores separados. O PR #222, já integrado na revisão base desta rodada, trata a reconciliação de cenas/LevelType; este incremento não altera o inventário de cenas, a fila recon ou o runtime.

| Evidência | Denominador no artefato | Limite |
| --- | --- | --- |
| Configuração remota | 14 tipos, 45 campos declarados | Preços e valores remotos efetivos não foram observados. |
| World Maker / PlayerPrefs | 6 tipos, 7 campos, 2 prefixos declarados | Prefixos não provam arquivos, serialização, migração ou escrita em runtime. |
| PersistentData | 185 tipos; 129 tipos de payload e 220 campos de payload | Formato efetivo do save, versão, migração e defaults seguem desconhecidos. |
| Conversores JSON | 5 tipos, 10 campos | Conversor não é prova de armazenamento local nem de protocolo remoto. |
| Localização | 48 entradas de framework em inglês; 26 linhas de países; 19 chaves de idioma declaradas; 4 códigos de fala comparados | A presença de uma chave não prova que o arquivo de tradução de UI está disponível. O código `id` está só do lado das falas nesta comparação, não uma conclusão sobre suporte geral ao indonésio. |

A baseline T001 identifica o APK-base **1.227 (228)**. Isso não atribui automaticamente essa versão, ou 1.230, a cada extração: a versão de origem permanece nula no índice enquanto não houver vínculo verificável. Os números acima não são aditivos e não representam percentual de paridade.

```bash
python3 tools/reconcile_data_inventory.py
python3 tools/reconcile_data_inventory.py --check
python3 -m unittest discover -s tools -p 'test_reconcile_data_inventory.py'
```

Reflexion: usar a versão da baseline como default seria uma junção sem evidência. A abordagem escolhida preserva as duas identidades separadas e testa esse limite. O restante da #97 continua aberto, especialmente inventário APK/bundles, controles, mídia e verificação dos formatos em runtime. Não houve validação Unity ou Android.
