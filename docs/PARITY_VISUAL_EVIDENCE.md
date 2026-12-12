# Evidência visual alinhada por cenário (#109)

`tools/parity_visual_compare.py` complementa a triagem aproximada e com deslocamento horizontal de `device_visual_diff.py`. Use capturas RGB PNG, sem redimensionar nem realinhar, do mesmo dispositivo, resolução, câmera e estado de jogo. Grave pelo menos duas execuções independentes do original 1.230 e uma do cliente com o mesmo roteiro. Em `build`, registre o identificador da versão/commit e o hash do APK; em `state`, identifique o passo, câmera, orientação e estado do roteiro comparado.

Exemplo de estrutura (preencha com evidências reais e guarde o manifesto junto às imagens):

```json
{
  "scenario": "cabin-entry",
  "originals": [
    {"image":"original-a.png","build":"1.230+<sha256-do-apk>","device":"<modelo/Android/GPU>","state":"entry-fixed-camera"},
    {"image":"original-b.png","build":"1.230+<sha256-do-apk>","device":"<modelo/Android/GPU>","state":"entry-fixed-camera"}
  ],
  "client":{"image":"client.png","build":"<commit-e-sha256-do-apk>","device":"<modelo/Android/GPU>","state":"entry-fixed-camera"},
  "regions":{"interior":[0,0,640,360]},
  "masks":[]
}
```

As coordenadas são pixels `[esquerda, topo, direita, base]`, com direita/base exclusivas. Máscaras são opcionais e precisam de `rect` e `reason`. Decida quais elementos dinâmicos excluir antes de comparar com o cliente; não use máscaras para esconder divergências. Preserve também a região `full` calculada pelo harness, que exclui somente as áreas documentadas.

```sh
python3 -m pip install Pillow numpy
python3 tools/parity_visual_compare.py out/device/cabin/manifest.json --out out/device/cabin/comparison.json
python3 -m unittest discover -s tools -p 'test_parity*.py'
```

O relatório inclui hashes SHA-256 e dimensões, todos os pares original × original e original × cliente, SSIM em luminância por blocos 8×8 agregados por região, fração de pixels RGB diferentes, erro absoluto RGB normalizado e distância Hamming de um hash perceptual DCT de 63 bits. Os extremos observados no original são **medições de ruído**, não limites de aceite. O status é sempre `measurement_only`; não muda V/L/C, não fecha cenário e não substitui a validação das seis dimensões. Os testes automatizados usam imagens sintéticas e não provam paridade no Android. Registre versão de Python, Pillow e NumPy junto às evidências quando executar a coleta real.
