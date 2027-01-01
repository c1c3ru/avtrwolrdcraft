# Evidências Android dos catálogos (#108)

A variante de entrega é `BuildAndroidSideBySide`: **Avatar World (teste)**,
`com.c1c3ru.avatarworldoffline.sbs`, **minSdk 26**, ARM64/IL2CPP, sem
Development Build. Não confundir com os comandos `BuildAndroidDevelopment`
e `BuildAndroidTest`. O minSdk da variante .sbs é aplicado depois da
configuração padrão para não alterar a compatibilidade das outras variantes.

## Preparar e validar em um checkout completo

Use um checkout limpo e dedicado; alterações locais e assets fora do Git
devem ser declarados. Instale o Unity da revisão definida em
`client/AvatarWorldClient/ProjectSettings/ProjectVersion.txt`, com Android
Build Support, SDK/NDK, OpenJDK e licença válida. Use os assets autorizados
e valide-os com o manifesto original antes de extraí-los (`sha256sum -c`,
no diretório dos arquivos). Não coloque APKs, assets, logs com dados pessoais
ou credenciais no repositório.

Com o executável do Unity em `UNITY_EDITOR`, rode as etapas em série, sem
outro Unity ativo no mesmo ambiente. Use um diretório novo para as evidências:

```bash
set -eu
: "${UNITY_EDITOR:?}" "${ASSET_MANIFEST:?}" "${ANDROID_BUILD_TOOLS:?}"
project="$PWD/client/AvatarWorldClient"
source_commit="$(git rev-parse HEAD)"
evidence="$(mktemp -d)"
# Preservar o caminho retornado para coletar XMLs, logs e manifestos.
printf 'Evidências: %s\n' "$evidence"
for mode in EditMode PlayMode; do
  "$UNITY_EDITOR" -batchmode -projectPath "$project" -runTests \
    -testPlatform "$mode" -testResults "$evidence/$mode.xml" \
    -logFile "$evidence/$mode.log"
done
# Bloqueia o APK se faltar evidência de testes em qualquer modo.
python3 tools/verify_unity_catalog_evidence.py \
  --edit-mode "$evidence/EditMode.xml" --play-mode "$evidence/PlayMode.xml" \
  --source-commit "$source_commit" > "$evidence/unity-tests.json"
test ! -e "$project/Builds/AvatarWorldOffline-sidebyside.apk"
"$UNITY_EDITOR" -batchmode -quit -projectPath "$project" -buildTarget Android \
  -executeMethod AvatarWorld.EditorTools.ProjectSetup.BuildAndroidSideBySide \
  -logFile "$evidence/android-build.log"
apk="$project/Builds/AvatarWorldOffline-sidebyside.apk"
"$ANDROID_BUILD_TOOLS/apksigner" verify "$apk"
python3 tools/verify_android_sbs.py "$apk" \
  --aapt "$ANDROID_BUILD_TOOLS/aapt" --source-commit "$source_commit" \
  --asset-manifest "$ASSET_MANIFEST" > "$evidence/apk-identity.json"
```

A inspeção dos XMLs exige resultados para as duas assembleias do projeto,
sem falha/inconclusivo, incluindo **os sete nomes completos dos casos atuais** de
`CatalogSearchTests` em EditMode: outro conjunto com a mesma contagem
não basta. Casos adicionais podem passar, mas nenhum dos testes de
catálogo pode ser pulado, duplicado ou falhar. O CI host verifica a lista
contra o código C# da revisão, usando XML sintético; não executa Unity. Salva contagens, inclusive casos pulados noutras suítes, e
hashes. Cada relatório deve conter exatamente uma assembleia correspondente
ao modo, sem a assembleia do modo oposto e sem assembleias aninhadas. Isso impede reutilizar um único XML misto com
hash diferente por mera formatação, duplicar a assembleia ou atribuir casos
de uma assembleia interna à assembleia esperada. Assembleias auxiliares
separadas continuam permitidas, respeitando as contagens e a política de skips.
A regressão sintética reproduziu cinco aceitações indevidas (dois modos,
assembleia duplicada e dois sentidos de aninhamento); os testes anteriores permanecem
inalterados. Não autentica quem gerou os XMLs: mantenha o comando, SHA e logs do
mesmo checkout. Arquivos antigos, JUnit genérico e logs sem XML não valem.

O validador do APK confere identidade e integridade e registra hashes.
Desde a correção #229, calcula os hashes de APK e manifesto antes e depois
da inspeção e rejeita alterações observadas, inclusive troca de mesmo tamanho.
A evidência usa os hashes iniciais somente quando ambos permanecem iguais.
Isso detecta alterações persistentes durante a inspeção, não é snapshot
atômico nem comprova a identidade do arquivo na chamada separada de
`apksigner`. Use o checkout e o diretório de evidências dedicados.
Recusa nomes ZIP duplicados, bibliotecas em outras ABIs e IL2CPP sem
cabeçalho ELF64 little endian, ET_DYN e máquina AArch64. A inspeção do
cabeçalho não valida o ELF completo nem a assinatura (conferida pelo
`apksigner` acima). Não confirma instalação, licença do conteúdo, nem
que os recursos foram usados pelo runtime. Preserve os XMLs, logs, manifesto e versão efetiva de Unity/SDK
junto ao SHA do commit para permitir repetir o processo. O teste automatizado
do validador usa apenas dados sintéticos, sem executar Unity.

## Aceite em aparelho

No aparelho de teste, confirme que o original continua instalado e que o
pacote .sbs é instalado separadamente. Registre modelo, Android, resolução
e hash do APK. Em modo avião, teste Home → Configurações → Catálogos: abas,
busca com e sem acento, mudança de categoria, paginação, detalhes, retorno
e idioma. Verifique o layout e a ausência de Development Console e de erros
repetidos. Não feche a issue com base apenas nos testes da lógica de busca ou
na inspeção estática do manifesto.

## Reflexion

O build e a visita ao aparelho são provas diferentes. Antes, a checagem
dos XMLs era manual; agora um comando explícito impede gerar evidência de
entrega se os testes certos não rodaram. Os testes do novo validador usam
XML sintético; não substituem a execução do Unity.
