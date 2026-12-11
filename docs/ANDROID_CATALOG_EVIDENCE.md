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
for mode in EditMode PlayMode; do
  "$UNITY_EDITOR" -batchmode -projectPath "$project" -runTests \
    -testPlatform "$mode" -testResults "$evidence/$mode.xml" \
    -logFile "$evidence/$mode.log"
done
# Conferir os dois XMLs (testes executados, incluindo CatalogSearchTests,
# sem nenhuma falha); logs ou código de saída zero sozinhos não bastam.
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

O validador confere identidade e integridade do APK e registra hashes; não
confirma instalação, licença do conteúdo, nem que os recursos foram usados
pelo runtime. Preserve os XMLs, logs, manifesto e versão efetiva de Unity/SDK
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
