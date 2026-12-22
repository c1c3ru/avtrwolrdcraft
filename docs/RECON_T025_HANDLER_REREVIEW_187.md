# T025: re-medição dos 9 callbacks de carga de cena em `ready` (#187)

Os 9 filhos `T025/HANDLER/*` em estado `ready` já tinham contrato (commit
94b5ce65b e leituras posteriores com llvm-objdump e bytes diretos), mas
nenhuma conferência dos bytes por uma segunda leitura. Todos registravam o
mesmo limite: o corpo era a janela até o próximo método do metadata, sem
prova de extensão nem de regiões de exceção.

`tools/recon_t025_handler_rereview.py` refaz cada um só a partir do
`libil2cpp.so` fixado e compara com o pacote anterior.

## Resultado

Os 9 são consistentes com o registro. Em todos, o corpo dado pela FDE do
`.eh_frame` é igual à janela do metadata, todas as instruções do corpo são
executadas por algum caminho e nenhum caminho é cortado.

| Tarefa | Método | Corpo (bytes) | Chamadas gerenciadas | Campos de `this` | Landing pads |
|---|---|---:|---|---|---:|
| 00005600 | BackgroundPlanetSoundHandler.OnBeforeSceneLoadStage1 | 140 | get_gameObject, LeanTween.cancel | lê e grava 0x58 | 0 |
| 00006999 | AvatarSpeechUIMenu.OnBeforeSceneLoadStage1 | 4 | salto direto para TrySaveUserDataToFile | — | 0 |
| 00006e43 | PersistentDataManager.OnBeforeSceneLoadStage2 | 4 | salto direto para SaveProgressInAllScenes | — | 0 |
| 0000784d | LevelKillArea.OnBeforeSceneLoadStage1 | 648 | GetData, IsMenuContainsPrefab, DestroyLevelItem e mais | lê 0x118 | 10, todos alcançados |
| 0000849b | LevelManager.OnBeforeSceneLoadStage2 | 12 | nenhuma | grava 0x3a (IsAboutToLoadScene = true) | 0 |
| 0000849c | LevelManager.OnBeforeSceneLoadStage3 | 112 | nenhuma (só ajudantes do runtime) | — | 0 |
| 000084fe | LevelScreenshotManager.OnBeforeSceneLoad | 4 | salto direto para TakeScreenshot | — | 0 |
| 000085cf | LevelNewAvatarManager.OnBeforeSceneLoadStage1 | 172 | get_gameObject, get_scene, get_name, String.op_Inequality, RestoreDoneButtonFlagsIfReloadedBeforePostInit | — | 0 |
| 00008659 | LevelMakerSwitcher.OnBeforeSceneLoadStage3 | 380 | GetUniqueMakerLevelSceneIDSuffix e outros | lê 0x48 | 0 |

## O que é conferido

1. **Corpo:** pela FDE do método (início, fim e LSDA), não pelo próximo
   método do metadata. Onde o contrato guarda o SHA-256 da janela, ele é
   comparado aos bytes (4 de 4 iguais).
2. **Chamadas:** cada `bl` e cada salto para fora do corpo, com o nome do
   índice de métodos. Alvos na seção `il2cpp` são código gerenciado e precisam
   aparecer no registro (por endereço ou nome). Alvos em `.text` são ajudantes
   do runtime (inicialização de metadados, de classe, barreira de escrita,
   lançamento de nulo) e em `.plt` são importações; o registro pode descrevê-los
   só pelo papel.
3. **Pares local→alvo:** todo par que o registro afirma dentro do corpo
   precisa ser uma chamada nos bytes (46 conferidos, 0 diferentes).
4. **Campos de `this`:** deslocamentos lidos e gravados por `x0` e cópias dele;
   todos aparecem no registro.
5. **Caminhos:** caminhada com arestas de exceção e switches
   (`recon_t026_movenext_paths`), sem truncamento.

## Limites

Isto é uma re-medição para a revisão independente, não a revisão
independente. Os efeitos dos métodos chamados, o comportamento em tempo de
execução e quem consome o estado gravado continuam fora. Evidência STATIC,
`game_executed=false`. A fila não muda: os 9 seguem `ready`.
