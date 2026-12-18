# T017: texturas, sprites, atlas e materiais no UnityFS base

Parte da #97. Este recorte audita as tabelas de objetos das cinco entradas
serializadas de `assets/bin/Data/data.unity3d` (baseline T001, 1.227/228).
A ferramenta exige o mesmo SHA-256 do APK e do membro registrados em T013 e
reconfere o diretório T014 antes da leitura com UnityPy fixado no repositório.

O JSON identifica cada objeto selecionado por membro (caminho e índice T014) e
`path_id` local, como string para preservar os 64 bits. A seleção usa IDs de
classes nativas de renderização, sem interpretar nomes ou conteúdo de pixels.
O denominador é a quantidade de objetos lidos nas cinco tabelas (5.642).

## Observado

- 42 objetos das classes selecionadas: 41 shaders e um material.
- Dos 41 shaders, 39 estão em `Resources/unity_builtin_extra` e 2 em
  `globalgamemanagers.assets`, que também contém o material.
- Não há `Texture2D`, `Sprite` ou `SpriteAtlas` nessas tabelas. Isso não mede
  ausência no APK inteiro, em outros pacotes, no split de assets ou no servidor.
- Não verifica dependências de materiais, pixels, páginas de atlas, cobertura
  visual nem execução Unity/Android. O split de assets e a reconciliação dos
  catálogos existentes com a identidade de origem continuam pendentes.

## Reproduzir

Na raiz, com `tools/requirements-avatar.txt` instalado:

```sh
python tools/reconcile_base_render_assets.py --apk /caminho/base.apk \
  --output reports/recon/t017_base_render_assets.json --check
python -m unittest discover -s tools -p 'test_reconcile*.py'
```
