# Notas — T026/STATE_MACHINE/020013da (filho 5/5 do lote 22)

Máquina: `<StartTests>d__1`, typedef 5080, token `0x020013da`,
dono `PWC.QA.RTA.RTAPanelLevelsSettingsPageUI`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — a exclusão registrada é consistente com a evidência
medida, mas a prova de que ela não esconde dependência exigida NÃO fecha.**
27 call sites não têm nome sem `metadata_methods.jsonl` (U1), um callee com
nome é ele próprio outro filho T026 em revisão no mesmo lote (U2), e o
resultado aguardado é um dicionário chaveado por tipos de nível do jogo
(U6). Nenhum contrato semântico de lifecycle foi fabricado. Este filho é
o "irmão" do 020013d7: mesma dupla de callees QA, mesma maquinaria de
await, diferindo no dono (painel de níveis, com `_runWithSwitchers`) e nos
helpers de suspensão.

## O que foi medido (nesta rodada)

1. **Censo** — `evidence/020013da.json` (39.269 bytes, SHA
   `2c1cf247d9038d701e1835f6b8107f12c60cb5b45d7178ba95c99f07c9579535`,
   baixado da main e re-verificado contra a spec): status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28882, token `0x060070d3`, rid 28883, slot 4,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fe7fc`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x21fe7fc–0x21feae4`, 744 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x21feae4`,
   `.bin` em `out/recon/t026-flow-census/020013da.bin`. O "bytes: 744" da
   spec é a contagem de bytes da inspeção, não o tamanho do JSON (39.269).
   Esta é uma máquina **async** (slot 4, struct `IAsyncStateMachine`, não
   enumerador).
2. **Bin + desassembly independente** — `evidence/020013da.bin` (744 bytes,
   SHA `54c06f138b88d5b912be2a1f1fad2a4e5691e4030e177c4e70eb6ee002a65e76`,
   re-verificado contra `inspection.sha256`), desmontado com capstone 5.0.7.
   Decodificação linear: 186 instruções; conjunto alcançável do censo: 173.
   As 13 fora do conjunto do censo são o bloco de landing-pad de exceção
   em `0x21fea24–0x21fea54` (treze `b` incondicionais para o handler em
   `0x21fea58`), alcançáveis só por dispatch de exceção, não por fluxo
   normal. Taken do censo: 18 sites; família b na janela completa: 31 — a
   diferença são exatamente os 13 `b` do landing-pad. RET: `0x21fea0c`
   (1, separado). Os 34 sites BL batem exatamente com os `calls` do censo
   (0 faltando, 0 sobrando).
   - Fluxo medido: entrada salva registradores e faz 6 BL `0x1b886e8` com
     ponteiros de classe (prólogo de init). Dispatch lê `<>1__state` no
     offset de campo `0x0` e carrega `<>4__this` (offset `0x28`): valor 0
     vai ao caminho de retomada do awaiter-1 (carrega o
     `TaskAwaiter<Dictionary<LevelWorldType, List<LevelType>>>` em offset
     `0x30`, desvia para `0x21fe914`); valor 1 vai ao caminho de retomada
     do awaiter-2 (carrega o `TaskAwaiter` em offset `0x38`, desvia para
     `0x21fe968`); qualquer outro valor toma o caminho de entrada nova: se
     `<>4__this` é nulo, desvia ao caminho BL `0x1b88980`; senão carrega
     dois ints do dono em offset `0x50`, chama
     `PWC.QA.RTA.RTALevelsTester.GetAllLevelsToTestAsync` (BL `0x21fdecc`),
     depois BL `0x2fdf860` e BL `0x2fc1134` sobre o resultado; se a
     checagem em `0x21fe910` falha, vai ao caminho de suspensão do
     awaiter-1 em `0x21fe9c8`; senão continua em `0x21fe914`. Em `0x21fe914`
     chama BL `0x2fc1164`, depois `PWC.QA.RTA.RTAManager.StartTestsAsync`
     (BL `0x22221b4`, 5 parâmetros, incluindo o flag `_runWithSwitchers`
     do dono, lido em offset `0x58`), depois `Task.GetAwaiter` e
     `TaskAwaiter.get_IsCompleted`; se o awaiter já está completo, chama
     `TaskAwaiter.GetResult`, põe o estado em -2 e chama
     `AsyncVoidMethodBuilder.SetResult`, e retorna via RET em `0x21fea0c`;
     senão grava o estado 1 e o awaiter em `<>u__2` (offset `0x38`), faz
     BL `0x1b88694` e BL `0x24e1920`, e retorna. O caminho de suspensão do
     awaiter-1 em `0x21fe9c8` grava o estado 0 e o awaiter em `<>u__1`
     (offset `0x30`), faz BL `0x1b88694` e BL `0x24dec90`, e retorna. O
     handler de exceção em `0x21fea58` chama
     `AsyncVoidMethodBuilder.SetException` (via os helpers `0x3f93xxx`/
     `0x1b88xxx`) e retorna pelo epílogo compartilhado.
   - Chamadas com nome (metadata_targets do censo, verbatim):
     `System.Runtime.CompilerServices.TaskAwaiter.GetResult`,
     `AsyncVoidMethodBuilder.SetResult`, `Task.GetAwaiter`,
     `TaskAwaiter.get_IsCompleted`, `AsyncVoidMethodBuilder.SetException`
     (mscorlib) e `PWC.QA.RTA.RTALevelsTester.GetAllLevelsToTestAsync`
     (`0x21fdecc`) e `PWC.QA.RTA.RTAManager.StartTestsAsync` (`0x22221b4`)
     (Assembly-CSharp, QA/RTA). Sem nome (metadata_targets []): **27
     sites** — BL `0x1b886e8` (6), BL `0x1b8885c` (1), BL `0x2fdf860`,
     `0x2fc1134`, `0x2fc1164`, BL `0x1b88694` (2), BL `0x24e1920`, BL
     `0x1b88980` (4), BL `0x3f939e0`, `0x1b886fc`, `0x1b88dac`, BL
     `0x3f939f0` (2), BL `0x3f93aa0`, `0x3f93ab0`, `0x1c4d150`,
     `0x1914dc0`, BL `0x24dec90`.
3. **file_offset** — delta `0x4000` re-derivado dos metadata_targets DO
   PRÓPRIO filho (7 alvos): GetResult `0x3283bd0` vs `0x327fbd0`, SetResult
   `0x3284328` vs `0x3280328`, GetAllLevelsToTestAsync `0x21fdecc` vs
   `0x21f9ecc`, StartTestsAsync `0x22221b4` vs `0x221e1b4`, GetAwaiter
   `0x33cbf2c` vs `0x33c7f2c`, get_IsCompleted `0x3283b04` vs `0x327fb04`,
   SetException `0x3284498` vs `0x3280498`. MoveNext: vaddr `0x21fe7fc` →
   file_offset `0x21fa7fc`. Os file_offsets dos 27 BL sem nome foram
   derivados aplicando o delta e estão sinalizados como tal no
   `result.json` (não são pinned por metadados).
4. **.cs do dono — EXISTE e foi lido** — `evidence/
   RTAPanelLevelsSettingsPageUI.cs` (994 bytes, SHA
   `27d21b0fc189a49a31fb627ec51ad13adf442dc336cb292daf8d89fa641d3830`).
   Struct `private struct <StartTests>d__1 : IAsyncStateMachine` (linhas
   5–18). Campos com offsets recuperados, que batem com os offsets lidos
   pelo desassembly: `<>1__state` int `0x0`, `<>t__builder`
   AsyncVoidMethodBuilder `0x8`, `<>4__this`
   RTAPanelLevelsSettingsPageUI `0x28`, `<>u__1`
   TaskAwaiter<Dictionary<LevelWorldType, List<LevelType>>> `0x30`,
   `<>u__2` TaskAwaiter `0x38`. Métodos de corpo vazio no Cpp2IL:
   `MoveNext()` (linha 13), `SetStateMachine` (16). `StartTests()`
   (linhas 31–32) com `[AsyncStateMachine(typeof(<StartTests>d__1))]`,
   assinatura `public virtual void StartTests()`. Classe dona
   `RTAPanelLevelsSettingsPageUI : RTAPanelIndexesSettingsPageUI` (linhas
   3–33, `public class`, namespace `PWC.QA.RTA`): campo `_runWithSwitchers`
   bool `0x58` (linha 20), métodos ctor, `GetLabelText_Internal`,
   `MaxCount_Internal`, `OnSetRunWithSwitchers(bool)` (linha 27),
   `StartTests()`. **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em
   todo o arquivo** (grep: 0/0). O arquivo tem só a struct e cinco métodos
   — nenhum chamador de `StartTests` é visível nele. Os tipos
   `LevelWorldType` e `LevelType` aparecem sem namespaces declarados (U6).
   O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
   estado, nenhuma ordem de await, nenhum comportamento de
   término/erro/cancelamento/SetStateMachine, nenhum byte de
   factory/builder, nenhuma evidência de que algo no jogo execute esta
   máquina.
5. **Dependência entre filhos excluídos** — o callee
   `GetAllLevelsToTestAsync` é ele próprio o filho T026 `020013ec`
   (`<GetAllLevelsToTestAsync>d__10`), listado em `specs_batch-22.json`
   como `excluded_reimplementation_scope_only` e em revisão no mesmo lote
   22 por outro trabalhador. A revisão da exclusão deste filho herda a
   revisão aberta daquele callee (U2). Igual ao filho 020013d7, com a
   diferença de que aqui o caminho de entrada lê o dono `<>4__this` e o
   flag `_runWithSwitchers`.
6. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
   `c1c36dfa…`, igual à base verificada pelo coordenador): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas; não
   modificado.
7. **Inputs externos** — HEAD checks feitos no filho 020013cd:
   `out/recon/il2cpp/libil2cpp.so` 404, `out/recon/il2cpp/
   global-metadata.dat` 404, `out/recon/il2cpp/metadata_methods.jsonl` 404.
   **Divergência:** a spec diz que `libil2cpp.so` está "404 on main (not
   versioned)"; o caminho antigo continua 404, mas o arquivo ESTÁ na main
   em `il2cpp_in/libil2cpp.so` (HEAD 200; commit d59ef7f3, SHA b63661fa…,
   conforme a BASE_NOTE do lote). Não baixado nesta rodada; sozinho ele não
   nomeia os 27 alvos BL sem `metadata_methods.jsonl`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 173 instr., método, janela, calls | `evidence/020013da.json` | `2c1cf247…` |
| Bytes da janela + desassembly capstone | `evidence/020013da.bin` | `54c06f13…` |
| Struct/campos/métodos Cpp2IL, linhas; StartTests | `evidence/RTAPanelLevelsSettingsPageUI.cs` | `27d21b0f…` |
| Callee 020013ec em revisão no lote 22 | `specs_batch-22.json` (entrada 020013ec) | lido |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `specs_batch-22.json` (entrada 020013da) | re-verificado por download |
| Inputs externos 404 / libil2cpp.so em il2cpp_in | HEAD checks raw.githubusercontent.com (filho 020013cd) | — |

SHAs dos inputs externos fixados (ausentes no caminho registrado):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`.

## A exclusão de escopo registrada

A fila registra disposição `excluded_reimplementation_scope_only` com o
motivo "Existing explicit QA/automation/lobby exclusion; retain inventory
and review dependencies", e o censo concorda
(`scope_disposition: excluded_reimplementation_scope_only`). A exclusão é
**consistente** com o medido: dono no namespace `PWC.QA.RTA`, classe-base
`RTAPanelIndexesSettingsPageUI` (UI de painel de testes por nível); entre os
alvos com nome só há maquinaria de await do framework (mscorlib) e métodos
QA do mesmo subsistema (`RTALevelsTester`, `RTAManager`); o fluxo observado
é um método async que aguarda a lista de níveis e depois inicia os testes,
passando o flag `_runWithSwitchers` do dono — forma de handler de botão de
painel RTA. Mas **não está provada**: 27 alvos BL sem nome podem, pela
evidência disponível, ser qualquer coisa (U1), incluindo três chamadas em
faixa Assembly-CSharp aplicadas ao dicionário de níveis aguardado; um
callee com nome é ele próprio outro filho T026 em revisão (U2); o resultado
aguardado é um dicionário chaveado por tipos de nível do jogo cujos
namespaces não aparecem no arquivo do dono (U6). A exclusão está
documentada e é plausível, não verificada; nenhum contrato semântico foi
fabricado a partir dela.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 27 alvos BL sem nome, em especial `0x2fc1134`,
  `0x2fc1164` e `0x2fdf860` (faixa Assembly-CSharp, aplicados ao dicionário
  de níveis). Resolve com: `metadata_methods.jsonl` + `global-metadata.dat`
  (`libil2cpp.so` já está no repo em `il2cpp_in/`).
- **U2** — o callee `GetAllLevelsToTestAsync` é o filho 020013ec, em
  revisão no mesmo lote 22; a prova deste filho herda a revisão daquele.
  Resolve com: veredito completo e revisado de 020013ec.
- **U3** — quem chama `StartTests()` (public virtual, sem chamador visível
  no arquivo de 994 bytes) e como o método async void é acionado. Resolve
  com: busca de call sites em todo o código + contrato da UI.
- **U4** — todo o lifecycle fora da janela de MoveNext: entrada/builder,
  estados/awaits completos, término, erro, cancelamento, SetStateMachine,
  efeitos.
- **U5 — dependências T022/T023/T024/T025**: T024 pending sem reconciliação,
  T025 pending; T022/T023 não examinados. A certificação final depende
  deles; o trabalho delimitado **não** esperou a conclusão deles.
- **U6** — tipos compartilhados com sistemas de jogo: `LevelWorldType` e
  `LevelType` são código de jogo ou de QA? E o que fazem as três chamadas
  sem nome aplicadas aos dados de nível? Resolve com: namespaces
  declarados (`global-metadata.dat` / árvore DiffableCs completa) +
  identidades de U1.
- **U7** — fronteira QA/RTA: nenhum `StartCoroutine` no arquivo do dono;
  o namespace é observação de nome, não evidência de runtime. Nenhuma
  afirmação de que seja uma coroutine Unity em execução — é um método
  async void, não um enumerador.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` para nomear os 27 alvos
   BL sem nome, em especial `0x2fc1134`, `0x2fc1164` e `0x2fdf860`;
   `libil2cpp.so` já está no repo em `il2cpp_in/` para os bytes dos
   callees (só leitura).
2. Veredito completo e revisado do callee filho 020013ec.
3. Namespaces declarados de `LevelWorldType`, `LevelType` (U6).
4. Busca de call sites de `RTAPanelLevelsSettingsPageUI.StartTests` em
   todo o código, para localizar o acionamento/UI wiring.
5. Revisão independente deste veredito parcial, e depois da revisão futura
   completa quando U1/U2/U5/U6 se resolverem.

## Divergências encontradas

**Duas.** (1) A spec (e os `input_refs` da fila) afirma que `libil2cpp.so`
está "404 on main" em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo
continua 404, mas o arquivo está na main em `il2cpp_in/libil2cpp.so`
(HEAD 200; commit d59ef7f3, SHA b63661fa…, conforme a BASE_NOTE). A
afirmação de localização da spec está desatualizada; isso não muda o
veredito, porque `metadata_methods.jsonl` continua 404. (2) O conjunto
alcançável do censo (173) omite 13 instruções da janela: o bloco de
landing-pad de exceção em `0x21fea24–0x21fea54` (treze `b` para o handler em
`0x21fea58`). A lista de calls do censo está completa (34/34); é uma nota
de cobertura de dispatch de exceção, não um erro do censo no fluxo normal.
Todo o resto bateu: censo == spec (SHA, bytes, status); fila == spec (id,
dono, máquina, token, dependências, aceite); `.cs` do dono == dono/máquina
do censo e da fila.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão registrada, não certifica lifecycle. Qualquer leitura futura que
  trate os 18 taken / o fluxo medido como contrato de lifecycle completo
  contradiz a evidência registrada aqui (janela limitada, corpo incompleto,
  U4).
- O veredito partial mantém o filho pending; a re-revisão deve começar por
  U1 (nomes dos 27 BL, em especial os três em faixa Assembly-CSharp) e U2
  (veredito do callee 020013ec).
