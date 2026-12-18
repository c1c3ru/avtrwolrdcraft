# T018: evidência de mídia versionada no cliente

Parte da #97. Este recorte distingue o catálogo **presente no cliente** das
extrações históricas do original em
[RECON_AUDIO_ANIMATION_COVERAGE](RECON_AUDIO_ANIMATION_COVERAGE.md) e
[RECON_SPINE_LINKS](RECON_SPINE_LINKS.md). O relatório lê os dois índices e a
árvore Git da mesma revisão. Não depende de checkout completo e não inclui
arquivos soltos ou modificações locais.

## O que a auditoria encontrou

- **2.781 linhas de áudio:** todas têm um único caminho candidato nas extensões
  auditadas em `Assets/Resources`, sem ausências ou ambiguidades nessa busca.
- **584 linhas Spine:** todos os esqueletos têm o arquivo esperado. Para as
  **576** linhas marcadas como renderizáveis, o atlas existe e a contagem de PNGs
  na pasta coincide com a declaração: **2.945** páginas. As outras 8 não são
  tratadas como renderizáveis.
- **Nenhum caminho de vídeo** com as extensões enumeradas sob `Assets`. Isso
  não exclui vídeo empacotado, remoto, com outra extensão ou no aplicativo
  original.

Esses números são de registros e caminhos, não de mídias únicas, reprodução
ou paridade. A checagem não decodifica áudio, não valida os nomes de páginas
dentro dos atlas nem comprova animações em execução. O split de dados original
e a validação Unity/Android continuam fora deste recorte; a #97 fica aberta.

## Reproduzir

Na raiz do repositório:

```sh
python tools/reconcile_client_media.py --output reports/recon/t018_client_media.json --check
python -m unittest discover -s tools -p 'test_reconcile*.py'
```

Para conferir a observação contra a base examinada originalmente, passe
`--ref 4d63b269509d735b3a065b94b2cb5486ef0730bb`. O relatório registra os SHA-256
dos dois índices, mas não precisa ser regravado por commits que não o afetem.
