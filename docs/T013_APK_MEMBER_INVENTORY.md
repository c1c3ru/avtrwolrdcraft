# T013: inventário dos membros ZIP do conjunto 1.227 (228)

Recorte da #97 / #95. Usa os três registros do T001 em
[`baseline.json`](../reports/recon/baseline.json); não refaz badging ou
verificação de assinatura, e não mistura os APKs 1.230 do aparelho com a
baseline 1.227. A fonte do recorte reproduzível é a árvore Git `ccad28e0`.

## Resultado estático

[`t013_apk_members.json`](../reports/recon/t013_apk_members.json)
materializa 182 entradas do APK base e 10 do split ARM64: **192 de 201**
ocorrências esperadas. Os dois APKs correspondem ao tamanho e SHA-256 do
T001. O split UnityDataAssetPack é representado nessa árvore apenas pelo
ponteiro Git LFS correspondente ao T001 (nove entradas esperadas, não
incluídas neste recorte). Entre as ocorrências lidas, 76 foram classificadas
por assinatura e 116 permanecem `unknown`; cinco grupos de conteúdo têm
SHA-256 repetido e nenhum APK inventariado tem nome de entrada repetido.
Assinatura de formato indica tipo provável, não valida a estrutura interna.

Cada linha é identificada por (APK, índice na ordem central do ZIP);
nomes repetidos não sobrescrevem ocorrências. O SHA-256 é do conteúdo
descomprimido, lido em blocos e com a validação de CRC do ZIP. Nada é
extraído em disco. O pacote externo é verificado antes da leitura e uma
contagem divergente interrompe o cálculo. Arquivos fora do conjunto T001,
dados aninhados (inclusive diretórios UnityFS), origens de rede, assinatura
de APK e comportamento Unity/Android ficam fora deste recorte. Não muda
o estado da fila ou o aceite da T013.

## Reprodução

Com o clone incluindo os objetos Git da revisão acima, extraia os três
blobs sem substituição Git LFS (não precisa mudar a sua cópia de trabalho):

```sh
membros_dir=$(mktemp -d)
for n in base.apk split_config.arm64_v8a.apk split_UnityDataAssetPack.apk; do
  git show "ccad28e0:apk/$n" > "$membros_dir/$n" || exit 1
done
python3 tools/reconcile_apk_members.py --apk-dir "$membros_dir" \
  --output reports/recon/t013_apk_members.json --check
python3 -m unittest discover -s tools -p 'test_reconcile_apk_members.py'
```

Com os três payloads da versão correta disponíveis, aponte `--apk-dir`
para esses APKs e use `--require-all` e um novo `--output`. O processo
falha se um arquivo estiver ausente, for apenas o ponteiro LFS ou não
corresponder à baseline. Não substitua o retrato dos blobs Git pelo
relatório local nem versione binários para rodar a ferramenta.
