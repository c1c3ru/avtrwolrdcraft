# Notas — T026/STATE_MACHINE/02001416 (filho 3/5 do lote 24)

Máquina: `<SaveScreenCaptureAsync>d__0`, typedef 5140, token `0x02001416`,
dono `PWC.QA.RTA.RTAScreenCapturer`, kind `async_metadata_interface`.
Base: fila revisão 2210, main HEAD `5b583264`, filho em estado `pending`,
disposição `excluded_reimplementation_scope_only`, dependências `T022,
T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

**Veredito: partial — hidden_dependency_proof NOT PROVEN, com dependência
oculta ENCONTRADA (nomeada).** A máquina chama `PazuCore.WindowManager
ShowClickBlocker` e `HideClickBlocker` — código de UI do jogo, não
ferramenta de QA. Uma reimplementação precisaria do comportamento do
`ClickBlocker` do `WindowManager`, então a exclusão QA/automation ESCONDE
uma dependência exigida e não pode ser aceita como registro puro de
exclusão. Além disso, 46 dos 81 call sites não têm identidade de
metadados. Nenhum contrato de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/02001416.json` (91.163 bytes,
   SHA `d171c65549cd400236d7f71bc95f14069a245052eca901e94a5325f333388f0c`,
   conferido contra a spec ANTES de usar): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`, 370
   instruções alcançáveis, 397 arestas (fallthrough 361, taken 35, RET 1),
   81 chamadas, `unknown_control: []`, `complete_body_proven: false`,
   `exception_edges_recovered: false`. Método MoveNext:
   `method_definition_index` 29101, token `0x060071ae`, rid 29102, slot 4,
   flags 481, `vaddr: 0x2234970`. Janela de inspeção: início `0x2234970`,
   `exclusive_stop: 0x2234fbc`, 1612 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x2234fbc`.
   Mesmas três assumptions do censo dos filhos 02001410/02001411.
2. **Bin do censo** — `out/recon/t026-flow-census/02001416.bin` (1612
   bytes, SHA `e8a2ed802eebbb999fe21744bedba3caa6fe98190098d3009ae1b7ce41829e73`,
   conferido contra `inspection.sha256` ANTES de desmontar).
3. **Desassembly independente (capstone 5.0.7)** — 403 instruções em
   varredura linear vs 370 alcançáveis no censo. Diferença exata de 33:
   um bloco contíguo `0x2234e70–0x2234ef0` com 33 instruções
   `b #0x2234ef4`, fora do conjunto alcançável do censo. Nenhum alvo de
   salto cai dentro do bloco e não há nenhuma instrução `br` indireta na
   janela — o bloco não tem entrada dentro da janela e foi registrado
   como inalcançável, não interpretado como dispatch de estados.
   - 81 `bl`, 0 `blr` — bate com as 81 chamadas do censo; 39 alvos
     distintos.
   - 1 `ret`, no endereço `0x2234d48`, contado separadamente (nunca como
     taken).
   - Prólogo: `sub sp, sp, #0x40`, saves de `x30/x23, x22/x21, x20/x19`,
     guarda de init estático (`adrp x20`, `ldrb w8` offset `0x710`,
     `tbnz w8, #0, #0x2234a04`), depois sequências `adrp+ldr+bl
     #0x1b886e8` de inicialização.
   - `x19` guarda `this` (`mov x19, x0` em `0x2234988`). `<>1__state` é
     `[x19]` (offset 0x0): `ldr w8, [x19]` em `0x2234a0c`. Acessos batem
     com os offsets do Cpp2IL: `[x19, #0x20]` fileName, `[x19, #0x28]`
     directory, `[x19, #0x30]` forceOverrideFile (bool, `ldrb`),
     `[x19, #0x38]` fullPath, `[x19, #0x40]` texture (Texture2D),
     `[x19, #0x48]` awaiter `<>u__1`.
   - Cauda do epílogo: `0x2234fa4 bl #0x3f93ab0`, `0x2234fa8 mov x20, x0`,
     `0x2234fac bl #0x3f939f0`, `0x2234fb0 mov x0, x20`, `0x2234fb4 bl
     #0x1c4d150`, `0x2234fb8 bl #0x1914dc0` (última instrução da janela).
   - A janela termina em `0x2234fbc`, que é exatamente o vaddr do callee
     nomeado `RTATasksUtils.SafeDelayAsync` (`next_metadata_start`).
4. **A dependência oculta — PazuCore.WindowManager (medida, nomeada)**:
   - `ShowClickBlocker`: `bl #0x1cb12dc` no site `0x2234c10` (1 site).
     Contexto: cadeia de carga do singleton (`adrp x8`; `ldr x8, [x8,
     #0x720]`; `ldr x8, [x8]`; `ldr x8, [x8, #0xb8]`; `ldr x0, [x8]`;
     `cbz x0, #0x2234e50`) e argumentos `fmov s0, wzr` / `mov x1, xzr`.
   - `HideClickBlocker`: `bl #0x1cb12f8` no site `0x2234c34` (1 site),
     mesma cadeia de carga (`cbz x0, #0x2234e64`), argumento `mov x1,
     xzr`.
   - Ambas são chamadas de instância através do `WindowManager.instance`
     carregado, com guarda de null. A máquina liga/desliga o bloqueador
     de clique do jogo ao redor da captura de tela.
   - `WindowManager.cs` (4120 bytes, 144 linhas, SHA
     `2c6b342e234d1335a82600b2cab7f0ab852b515199f8703ee456a76d98ab27f1`,
     baixado do main): `namespace PazuCore` (linha 1); `public class
     WindowManager : MonoBehaviour` (linha 3); `public static
     WindowManager instance` (linha 47); `ClickBlocker clickBlocker`
     (linha 56); `List<Window> _openWindows` (linha 59); membros
     `Awake`, `Start`, `Update`, `OpenWindow`, `CloseAllWindows`,
     `ShowMessage`, `ShowErrorMessage`, `ShowSuccessMessage`,
     `OpenNotification`, `OpenPerentalControlWithAction`; `HideClickBlocker`
     (linha 104); `ShowClickBlocker(float visibleAfterDuration = 0)`
     (linha 131). É o gerenciador de janelas/UI do jogo, com
     `MonoBehaviour`, singleton e estado de janelas abertas — código de
     jogo, não ferramenta de QA. Reimplementar esta máquina exigiria o
     comportamento do `ClickBlocker` desse gerenciador.
5. **Outras chamadas nomeadas (33 sites, 23 distintos)** — nenhuma fora
   de QA/UnityEngine/System: `RTAScreenCapturer.GetNextFreePath_Internal`
   (`0x2234820`, 1), `RTATasksUtils.SafeDelayAsync` (`0x2234fbc`, 2),
   `RTATaskCoroutineBridge.WaitEndOfFrame` (`0x2235098`, 1),
   `UnityEngine.Screen.get_width` (`0x3caca80`, 2),
   `get_height` (`0x3cacaa8`, 2), `Texture2D..ctor` (`0x3cb4d6c`, 1),
   `ReadPixels` (`0x3cb5390`, 1), `Apply` (`0x3cb5170`, 1),
   `ImageConversion.EncodeToPNG` (`0x3ce67c4`, 1), `Debug.Log`
   (`0x3ca5578`, 1), `String.IsNullOrEmpty` (`0x31dffdc`, 2),
   `String.Concat` (`0x31dfffc`, 1; `0x31dfa68`, 1),
   `Directory.Exists` (`0x32b4054`, 1), `CreateDirectory`
   (`0x32b3904`, 1), `File.Exists` (`0x32a6838`, 1), `Delete`
   (`0x32b6458`, 1), `WriteAllBytes` (`0x32b778c`, 1),
   `Task.GetAwaiter` (`0x33cbf2c`, 3), `TaskAwaiter.GetResult`
   (`0x3283bd0`, 3), `get_IsCompleted` (`0x3283b04`, 3),
   `AsyncTaskMethodBuilder.SetResult` (`0x32849c0`, 1), `SetException`
   (`0x3284a64`, 1).
6. **Chamadas sem nome (46 sites, 14 alvos distintos)** — caracterizadas
   por leitura de faixa (HTTP 206, 64 bytes) em `il2cpp_in/libil2cpp.so`:
   - Thunks/stubs/wrappers (34 sites): `0x1b88694` (10), `0x1b886fc` (2),
     `0x1b8885c` (6, tabela de 5 `b`), `0x1b88970` (1, tabela de 2 `b`:
     `b #0x1bd86d0; b #0x1bd8610`), `0x1b88dac` (1), `0x3f939e0` (1),
     `0x3f939f0` (2), `0x3f93aa0` (1), `0x3f93ab0` (1) — stubs GOT na
     `.plt`; `0x1b886e8` (9, wrapper de 5 instruções com `dmb ish` +
     `ret`).
   - Prólogos de função real, identidade não fixada (11 sites, 3 alvos):
     `0x1b88980` (7), `0x1c4d150` (1), `0x24d1438` (3).
   - Alvo em bytes não-código (1 site): `0x1914dc0` — mesmos primeiros
     bytes (`b32213e2…`) dos filhos anteriores (U3).
   - Arquivos de prova: `probe_<alvo>.bin` (64 bytes cada) neste diretório.
7. **file_offset (delta 0x4000, re-derivado)** — todos os 35
   `metadata_targets` do próprio filho mostram
   `vaddr - file_offset = 0x4000` (conferido por programa, 0 divergências).
   MoveNext: vaddr `0x2234970` → file_offset `0x2230970`. O delta foi
   provado pelos program headers ELF (lidos na rodada do filho 02001410
   e reutilizados aqui) e pela igualdade de bytes `.so` == `.bin` no
   filho 02001410. `file_offset` incluído em `methods.move` e em cada
   entrada de `calls[]` (e nos probes).
8. **.cs do dono — EXISTE e foi lido** — `RTAScreenCapturer.cs` (956
   bytes, 31 linhas, SHA
   `921317a22b28037092519c3d79667333ddf1fb74a4966e33675e7c2aae6eb7ff`):
   - Struct `<SaveScreenCaptureAsync>d__0 : IAsyncStateMachine` (linhas
     6–20): `<>1__state` int 0x0 (8), `<>t__builder`
     `AsyncTaskMethodBuilder` 0x8 (9), `fileName` string 0x20 (10),
     `directory` string 0x28 (11), `forceOverrideFile` bool 0x30 (12),
     `<fullPath>5__2` string 0x38 (13), `<texture>5__3` Texture2D 0x40
     (14), `<>u__1 TaskAwaiter` 0x48 (15). `MoveNext()` vazio (17);
     `SetStateMachine` com `[DebuggerHidden]` vazio (20).
   - `GetNextFreePath_Internal(string fullPath)` (linha 25).
   - Função de início: `[AsyncStateMachine(typeof(<SaveScreenCaptureAsync>d__0))]`
     (27), `public static Task SaveScreenCaptureAsync(string fileName,
     string directory, bool forceOverrideFile)` (28), corpo vazio no
     Cpp2IL. **A função de início sozinha NÃO certifica a coroutine** —
     e aqui nem é coroutine `IEnumerator`: é async baseada em `Task`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine`** (grep: 0).
   - Tipos no arquivo do dono: `string`, `bool` (System), `Texture2D`
     (UnityEngine). Nenhum tipo de namespace de jogo aparece NO ARQUIVO
     DO DONO — a dependência de jogo aparece nos callees nomeados
     (PazuCore), não nos campos.
   - Nenhum chamador de `SaveScreenCaptureAsync` visível no arquivo (U4).
   - A máquina aguarda `RTATaskCoroutineBridge.WaitEndOfFrame` (callee
     nomeado, 1 site) — ponte de QA, não gatilho de jogo.
9. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
   `c1c36dfa…`): estado `pending`, dependências `T022/T023/T024/T025`, 0
   attempts, `lease=null`, `review=null`, `scope.reason`: "Existing
   explicit QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
10. **Inputs externos** — sondas HEAD feitas na rodada do filho 02001410
    e válidas para este filho (mesmos caminhos): `global-metadata.dat`
    404, `metadata_methods.jsonl` 404, `out/recon/il2cpp/libil2cpp.so`
    404, `il2cpp_in/libil2cpp.so` 200.

## A checagem central, item por item

- (a) Callees alcançam código de jogo? **SIM — provado por nome.**
  `PazuCore.WindowManager.ShowClickBlocker` e `HideClickBlocker` são
  código de UI do jogo (`MonoBehaviour` singleton com `ClickBlocker` e
  lista de janelas abertas). A reimplementação precisaria desse
  comportamento. A exclusão esconde dependência exigida.
- (b) A máquina é acionada por código de jogo ou só pelo harness de QA?
  **Não fecha.** Nenhum chamador de `SaveScreenCaptureAsync` é visível
  no arquivo do dono; o método é `public static` e, em princípio,
  chamável de qualquer lugar.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Fecha dentro
  do arquivo do dono** (só `string`/`bool`/`Texture2D`/builder) — mas os
  CALLEES nomeados compartilham o singleton `WindowManager.instance`
  do jogo, o que é a dependência encontrada em (a).
- (d) O motivo de exclusão registrado bate com bytes + .cs? **Não bate
  como exclusão pura.** O dono é QA (`PWC.QA.RTA`) e a maioria dos
  callees nomeados é QA/engine/System, mas a máquina depende
  nominalmente do `WindowManager` do jogo para bloquear cliques durante
  a captura. O motivo "QA/automation exclusion" descreve a origem da
  máquina, não a ausência de dependência de jogo.

## Divergências encontradas

1. **spec desatualizada sobre o `.so`**: mesma divergência dos filhos
   anteriores — `out/recon/il2cpp/libil2cpp.so` é 404, mas o arquivo ESTÁ
   no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3).
2. **403 vs 370 instruções**: diferença exata do bloco inalcançável de
   33 instruções (`0x2234e70–0x2234ef0`); não é erro do censo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade de 46 call sites / 14 alvos sem nome. Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — se algum dos 3 prólogos reais sem nome é MAIS código de jogo
  (11 sites). A dependência `WindowManager` NÃO é unknown: está nomeada,
  medida e registrada no veredito.
- **U3** — o que faz o `bl #0x1914dc0` final, cujos bytes não são código
  ARM64 no `.so` verificado. Resolve com identificação com símbolos/
  metadados desse endereço.
- **U4** — quem chama `SaveScreenCaptureAsync`, em que timing, o que
  acontece em parada/destruição do host. Resolve com resolução de
  call-sites + observação em runtime.
- **U5** — dependências T022/T023/T024/T025 (T024 pendente, T025
  parcial). Resolve com a reconciliação/aceite delas no plano do pai.
- **U6** — toda a semântica de lifecycle (estados, yields, término,
  erro, cancelamento, arestas de exceção, corpo além da janela). Os
  efeitos observáveis (criar diretório, escrever/deletar arquivo,
  ligar/desligar ClickBlocker) são chamadas nomeadas, não uma sequência
  certificada. Resolve com prova de corpo completo; depende de U1/U5.
- **U7** — por que o compilador emitiu o bloco morto de 33 `b`
  idênticos. Não afeta o fluxo medido.
- **U8** — cobertura global (outros 448 filhos, 458 eventos, 1147
  closures). Fora do escopo deste filho.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: método, janela, 370 instr., 81 chamadas, assumptions | `out/recon/t026-flow-census/02001416.json` (local `census_02001416.json`) | `d171c655…` |
| Bytes da janela (1612 B) | `out/recon/t026-flow-census/02001416.bin` (local `census_02001416.bin`) | `e8a2ed80…` |
| Desassembly independente, 403 instr., 1 RET, bloco de 33 | capstone 5.0.7 sobre o `.bin` verificado | — |
| Chamadas PazuCore + contexto singleton | capstone sobre o `.bin` + censo | — |
| Classe/struct/campos/métodos, linhas; ausência de StartCoroutine | `RTAScreenCapturer.cs` | `921317a2…` |
| WindowManager é código de jogo (namespace, MonoBehaviour, ClickBlocker) | `WindowManager.cs` | `2c6b342e…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Spec do filho (SHA do censo conferido) | `specs_batch-24.json` | `7a2cc57d…` |
| Probes de alvos (64 B cada), headers ELF | `probe_<alvo>.bin`, `so_header.bin`, `so_shdrs.bin` | range reads 206 |

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e
  o aceite do pai (T026) continua bloqueado por T024/T025.
- O veredito é **partial com dependência oculta encontrada**: este filho
  NÃO deve ir para done como registro de exclusão sem que a dependência
  `PazuCore.WindowManager` seja resolvida (reclassificação do escopo,
  aceite da dependência no plano do pai, ou prova de que
  `ShowClickBlocker`/`HideClickBlocker` não são necessários à
  reimplementação — o que os bytes não mostram). O que viraria
  `accept_exclusion_record`: nenhuma das evidências medidas permite
  isso; seria preciso reverter o achado com prova contrária.
- Nenhum estado, transição ou efeito de lifecycle foi afirmado: o
  `result.json` não é um contrato temporal.
