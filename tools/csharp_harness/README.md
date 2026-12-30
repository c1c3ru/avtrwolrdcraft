# Harness C# sem Unity

Compila `Core/Pointer/*.cs`, `Core/Persistence/*.cs`, `SceneMusic.cs` e os arquivos de animação contextual
(`CACatalog`, `ContextualAnimationRules`, `SceneCAInstances`, `SceneCAPreview`, `CAEligibility`, `CAMenuPages`, `CATransitions`, `AvatarKind`, `Loc`) do
cliente e os testes EditMode engine-free (`DragIntentDetectorTests`, `DropTargetOrderingTests`, `CameraPanMathTests`,
`SaveGateTests`, `SceneSpeakerStateTests`, `SceneCAPreviewTests`, `CAEligibilityTests`, `CAMenuPagesTests`, `CATransitionsTests`) com um shim
mínimo de NUnit (`NUnitShim.cs`) e os executa. Inclui também os seis testes existentes de
`OfflinePhoneSessionTests` e quatro controles do shim (`NUnitShimTests`). A suíte inclui também os seis testes existentes de
`SceneMusicSessionTests`, que exercitam a restauração da faixa após sair ou desligar a caixa e o isolamento entre cenas, sem áudio real.

```bash
cd tools/csharp_harness && ../../../../tools/dotnet/dotnet build --no-incremental --nologo -v q && ../../../../tools/dotnet/dotnet bin/Debug/net8.0/Harness.dll     # SDK em tools/dotnet (não versionado; ajuste o caminho se necessário)
```

Também compila as classes reais de estado e loja offline e executa `LocalStoreAtomicityTests` (sem serialização ou Unity).

Saída esperada nesta revisão: `77 passed, 0 failed`. Use `build --no-incremental` ao acrescentar arquivos: um binário
reutilizado pode executar menos testes sem avisar. O shim só implementa os `Assert` usados; um `Assert` novo falha na compilação de
propósito. **Não substitui o Unity Test Runner**: serve para checar rápido a lógica pura. Os mesmos arquivos de teste
rodam no Unity (`AvatarWorld.Core.Tests`).
