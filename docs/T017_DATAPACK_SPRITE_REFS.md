# T017: referências de sprites em sharedassets253.assets

Complemento da amostra gráfica do PR #249 para a issue #97.
O script confere tamanho e SHA-256 do datapack contra T013 e
confere posição, tamanho e hash da entrada contra a amostra T017.
Só extrai `sharedassets253.assets`, sem carregar o pacote completo no
UnityPy. Os PathIDs são locais ao arquivo e registrados como texto.

- **19 de 19 sprites** têm textura principal local, da classe `Texture2D`.
  São 19 texturas distintas entre as 23 da tabela desse arquivo.
- Os 19 ponteiros de textura alfa separada e os 19 ponteiros de atlas
  estão nulos. Isso não descarta transparência embutida na própria textura
  nem o uso de atlas em outros arquivos ou em execução.
- As outras quatro texturas não são alvo do campo de textura principal
  desses sprites. Isso não significa que estejam sem uso.

O recorte cobre `m_RD.texture`, `m_RD.alphaTexture` e `m_SpriteAtlas`.
Não decodifica imagens nem cobre texturas secundárias, materiais, vínculos
de cena ou carregamento no Unity/Android.

## Reproduzir

Com `tools/requirements-avatar.txt` instalado e o membro extraído do split
verificado contra T013:

```sh
python tools/reconcile_datapack_sprite_refs.py --bundle /caminho/datapack.unity3d \
  --output reports/recon/t017_datapack_sprite_refs.json --check
python -m unittest discover -s tools -p 'test_reconcile_datapack_sprite_refs.py'
```
