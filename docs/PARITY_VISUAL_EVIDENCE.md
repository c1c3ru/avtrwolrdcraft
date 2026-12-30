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

## Proveniência para novas coletas (manifesto v2)

Use o roteiro de aparelho da #185 e o APK instalável da #229. Preserve o manifesto
v1 para medições históricas; para novas evidências, acrescente
`"schema_version": 2` no nível raiz e mantenha as chaves existentes.

| Campo adicional | Onde | Como preencher |
| --- | --- | --- |
| `session_id` | Cada captura | ID da execução, registrado durante a coleta. Use um ID diferente em cada execução do roteiro, inclusive para o cliente. |
| `display_profile` | Cada captura | Mesmo perfil em todas: por exemplo, orientação, escala de interface e configurações de renderização. Use `device` para identificar o mesmo aparelho, não só o modelo, sem expor serial. |
| `image_sha256` | Cada captura | SHA-256 do PNG original arquivado; calcule com `sha256sum`. |
| `apk_sha256` | Cada captura | SHA-256 do APK utilizado. Os originais devem declarar o mesmo hash, diferente do APK do cliente. |
| `apk` | Só no cliente | Caminho do APK arquivado, relativo ao manifesto. Mantenha o binário em armazenamento autorizado, não no Git. |
| `source_commit` | Só no cliente | SHA Git completo (40 caracteres) do código usado para compilar o APK. |

```sh
python3 tools/parity_visual_compare.py out/device/cabin/manifest.json \
  --require-provenance --out out/device/cabin/comparison.json
```

Use um arquivo de saída novo por coleta e só arquive o relatório se o comando
terminar com código zero. O CLI retorna código 2 se `--out` já existir,
inclusive se for um link simbólico. Isso evita sobrescrever o PNG, o manifesto,
o APK ou uma medição anterior por engano. Para repetir a medição, use um novo
nome de saída. Os testes do CLI cobrem essas colisões com arquivos sintéticos.
O JSON é escrito e sincronizado em um temporário no diretório de destino;
somente depois recebe o nome final por uma ligação física sem sobrescrita.
Uma falha de escrita, incluindo limite de tamanho ou falta de espaço,
não deixa relatório parcial com nome final. Se outra execução criar o
destino antes da publicação, a primeira saída permanece intacta. Use um
sistema de arquivos que suporte hardlinks (por exemplo, ext4 ou NTFS);
sem esse suporte, o comando falha explicitamente, sem cópia alternativa.
As permissões do relatório são as do temporário (normalmente 0600 em
POSIX); compartilhe a evidência apenas com o público autorizado.
Uma interrupção abrupta ou falha na limpeza pode deixar um temporário
`.parity-report-*.tmp`; não arquive esse arquivo como evidência. Não há
garantia de persistência do nome após perda de energia. O teste sintético
no Linux usa limite real de tamanho de arquivo em um subprocesso e
verifica que uma nova tentativa produz JSON completo. O workflow
`Visual parity evidence (synthetic)` executa regressões do comparador
e da publicação em Linux/Python 3.12 com NumPy e Pillow fixados; não
baixa capturas privadas nem valida o Android.
O modo estrito rejeita manifestos legados; o v2 sempre
verifica os hashes dos PNGs e do APK local do cliente, mesmo sem a flag. Registra
sessões, perfil, digest do binário e revisão no relatório. O APK original não
é lido: seu hash e os demais metadados de coleta são declarações do operador.
Se o digest verificado do APK cliente coincidir com o digest declarado do
original, o v2 rejeita a medição (código 2, sem relatório), ainda que os
PNGs, nomes de build e sessões sejam diferentes. O teste sintético
reproduz esse erro com e sem `--require-provenance`; a divergência de
hash é necessária, mas não comprova que o APK correto foi instalado.
Baseline: 17 testes visuais aprovados; novo controle falhou nos dois
subcasos antes da correção e passou depois (18/18 visuais, 30/30 com
a suíte de cenários; Python 3.12, NumPy 2.3.5, Pillow 13.0.0).
Os checks não provam que as sessões ocorreram, que o APK foi instalado ou que veio
do commit declarado. Arquive o comprovante de build/instalação e o roteiro junto
com as evidências. PNGs idênticos podem resultar de sessões distintas e não são
rejeitados só por terem o mesmo hash. O CLI rejeita referências ao mesmo arquivo
(inclusive hardlinks e links simbólicos) em qualquer par de capturas; isso não
prova que cópias independentes sejam provenientes de sessões distintas. O status
continua `measurement_only`; calibração real, limiares e aceite Android não foram
realizados por esta entrega.
