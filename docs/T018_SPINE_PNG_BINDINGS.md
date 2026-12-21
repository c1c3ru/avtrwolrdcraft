# T018: dimensões PNG, texturas substitutas e candidatos de origem (#97/#203)

Base examinada: `0c2ef52e32cd23ae8c33629f76da72b2f46322df`.
Este recorte recompõe os dois levantamentos locais anteriores e acrescenta
candidatos de origem a partir do relatório histórico versionado
`out/recon/tasks/T032/spine-links.json`. Não modifica o cliente, a fila
de reconstrução, os arquivos PNG nem as fontes originais.

## 1. Dimensões e texturas especializadas

| Métrica | Resultado |
|---|---:|
| Páginas do índice com PNG IHDR verificável | 2.945/2.945 |
| Dimensões iguais | 625 |
| Dimensões divergentes | 2.320 |
| Divergências do mesmo PNG transparente conhecido de 1×1 | 2.139 |
| Outras divergências | 181 |

O bloco IHDR é verificado por assinatura, comprimento e CRC. O blob
Git `145a07dbcb5cf07a4a8560492854177f3d6ce292` é repetido nas 2.139
páginas; o pixel RGBA (0,0,0,0) foi verificado por Pillow. Nas demais
181 páginas, 179 têm ambos os eixos em potência de dois e 153 têm ao
menos um eixo menor do que o declarado. Não se infere quando surgiu
o redimensionamento nem se altera o PNG automaticamente.

Os cinco pares atlas/skeleton entre Resources/Spine e
Resources/AvatarSpine são byte-idênticos. Foram examinadas 5.546 peças
dos catálogos especializados. Um candidato é creditado somente se
template, nome de página e caminho de roupa coincidirem e o caminho
não apontar ao mesmo blob transparente conhecido.

| Família | Páginas transparentes | Candidato no próprio catálogo | Sem candidato |
|---|---:|---:|---:|
| Baby | 246 | 125 | 121 |
| Toddler | 447 | 313 | 134 |
| Cat | 423 | 412 | 11 |
| Dog | 794 | 764 | 30 |
| Horse | 229 | 227 | 2 |
| **Total** | **2.139** | **1.841** | **298** |

A rota está sustentada por AvatarKinds.ResourceFolder,
AvatarGpuRuntime.LoadItemTextures e PetGpuRuntime.LoadPage: a textura
é resolvida por nome de página/material e arquivo de Clothing. A rota
genérica SpineLibrary é distinta; não se presume que toda chamada
execute a substituição. Os 1.841 são candidatos de catálogo, não
comprovação de uso ou aparência final.

## 2. Candidatos de origem para próximos testes

O relatório histórico T032 registra materiais e referências a Texture2D.
Para cada página divergente confrontamos o nome exato de mainTex, com
fileID 0, no arquivo indicado pelo índice. Quando há a nota explícita
"atlas resolved in external file", usamos esse arquivo e preservamos
a proveniência da nota. Nos demais casos o arquivo de origem do skeleton
é apenas candidato. PathID é local a esse arquivo; nomes de outras
famílias ou arquivos não provam identidade.

| Grupo | Um candidato de PathID | Múltiplos | Sem candidato |
|---|---:|---:|---:|
| 181 outras divergências dimensionais | 179 | 2 | 0 |
| 298 páginas transparentes sem candidato no catálogo especializado | 101 | 197 | 0 |

Os dois casos ambíguos das 181 são Baby_Gym_L24 e Crib_Mobile_Arm_01.
Os dois casos anteriormente sem origem (Simple_Slide_Avatar_Slider e
Water_05_L76) têm a nota explícita de atlas externo em resources.assets;
ambos apontam ao candidato Water_05_L76, PathID 58361. São referências
do histórico, não uma nova inspeção do Texture2D no APK.
Das 298, 25 têm nome exato de template em outro catálogo de família:
não creditar isso como substituição válida.

A próxima etapa é inspecionar o Texture2D original dos candidatos únicos
e confirmar os materiais/skeletons dos casos múltiplos; nenhuma das
duas auditorias demonstra UV, pixels originais, seleção de uma skin,
renderização no Unity ou paridade Android. #97/#203 continuam abertas.

## Reprodução

```sh
python tools/reconcile_spine_png_bindings.py --ref 0c2ef52e32cd23ae8c33629f76da72b2f46322df --output reports/recon/t018_spine_png_bindings.json --check
python -m unittest discover -s tools -p 'test_reconcile_spine*.py'
```

Para exportar todos os registros individuais, execute sem --check e
adicione `--details /tmp/t018-full-mismatches.json`, com destino de
resumo separado. O relatório contém o hash da lista integral, o hash
do índice e o hash do relatório T032.
