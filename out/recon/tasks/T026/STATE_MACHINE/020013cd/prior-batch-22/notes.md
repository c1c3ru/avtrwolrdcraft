# Notas — T026/STATE_MACHINE/020013cd (filho 1/5 do lote 22)

Máquina: `<WaitFor>d__5`, typedef 5067, token `0x020013cd`,
dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — a exclusão registrada é consistente com a evidência
medida, mas a prova de que ela não esconde dependência exigida NÃO fecha.**
Cinco alvos BL não têm nome sem `metadata_methods.jsonl` (U1) e o delegate
`Func<Boolean>` invocado é fornecido pelo chamador, sem call site localizado
(U2). Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `evidence/020013cd.json` (16.503 bytes, SHA
   `f48f29efe1cd9b9bdbde332edc5850d4318310cef2e4651dae73da7312b4e785`,
   baixado da main e re-verificado contra a spec): status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28830, token `0x0600709f`, rid 28831, slot 6,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fca58`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x21fca58–0x21fcb7c`, 292 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x21fcb7c`,
   `.bin` em `out/recon/t026-flow-census/020013cd.bin`. O "bytes: 292" da
   spec é a contagem de bytes da inspeção, não o tamanho do JSON (16.503).
2. **Bin + desassembly independente** — `evidence/020013cd.bin` (292 bytes,
   SHA `06ea9f5927b99f951074d5bb1f4fba984bbdb590433e6751ffe7dc6766e2e706`,
   re-verificado contra `inspection.sha256`), desmontado com capstone 5.0.7.
   Cruzamento exato com o censo: 73 instruções; conjunto de endereços
   alcançáveis idêntico (0 no censo sem desmontar, 0 desmontado fora do
   censo); 10 taken strict (RET nomeado à parte, nunca contado como taken);
   9 sites BL/BLR idênticos aos `calls` do censo.
   - Taken (10): sites `0x21fca70`, `0x21fca9c`, `0x21fcaa0`, `0x21fcab0`,
     `0x21fcae0`, `0x21fcb10`, `0x21fcb28`, `0x21fcb30`, `0x21fcb44`,
     `0x21fcb4c`. RET: `0x21fcb74` (1, separado).
   - Fluxo medido: entrada carrega um flag de init de classe e faz dois BL
     para `0x1b886e8` com ponteiros de classe carregados. Dispatch lê o int
     no offset de campo `0x10` (`<>1__state`): valor 1 vai ao caminho do
     timer; qualquer outro valor diferente de zero vai ao retorno false;
     valor 0 inicializa o estado em -1 e o float em `0x38`
     (`<safeTimer>5__2`) em 0, e cai na checagem da condição. Caminho do
     timer (estado 1): carrega `<safeTimer>5__2`, chama
     `UnityEngine.Time.get_deltaTime`, acumula, compara com
     `extraTimeToWait` (offset `0x20`) + 1.0; enquanto o acumulado for <= o
     limite, vai à checagem da condição; senão monta string a partir do
     campo `stackTrace` (offset `0x28`) via `System.String.Concat`, chama
     `UnityEngine.Debug.Log` e retorna false. Checagem da condição: carrega
     o campo `Func<Boolean>` em offset `0x30`; se nulo, desvia para
     `0x21fcb78` (BL `0x1b88980`) cujo fallthrough sai da janela de inspeção
     no exclusive stop. Senão invoca o delegate via BLR x9; resultado false
     retorna false; resultado true zera `<>2__current` (offset `0x18`),
     faz BL `0x1b88694`, põe o retorno em 1 e retorna via RET em `0x21fcb74`.
   - Chamadas com nome (metadata_targets do censo, verbatim):
     `UnityEngine.Time.get_deltaTime` (`0x3cd1b3c`),
     `System.String.Concat` (`0x31d3914`), `UnityEngine.Debug.Log`
     (`0x3ca5578`) — só engine/framework, nenhum namespace de jogo.
     Sem nome (metadata_targets []): BL `0x1b886e8` (2 sites), BL
     `0x1b88694`, BL `0x1b88980`, BL `0x1b8885c`, e o BLR x9 (delegate do
     chamador).
3. **file_offset** — delta `0x4000` re-derivado dos metadata_targets DO
   PRÓPRIO filho: get_deltaTime `0x3cd1b3c` vs `0x3ccdb3c`, Concat
   `0x31d3914` vs `0x31cf914`, Log `0x3ca5578` vs `0x3ca1578`. MoveNext:
   vaddr `0x21fca58` → file_offset `0x21f8a58`. Os file_offsets dos 5 BL sem
   nome foram derivados aplicando o delta e estão sinalizados como tal no
   `result.json` (não são pinned por metadados).
4. **.cs do dono — EXISTE e foi lido** — `evidence/QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274fb8fde52be6a133584f3e086fbcc370cc884236cd4fad9d967410e71`,
   idêntico ao SHA verificado no piloto — arquivo inalterado desde então).
   Classe `private sealed class <WaitFor>d__5 : IEnumerator<Object>,
   IEnumerator, IDisposable` (linhas 267–306). Campos com offsets
   recuperados, que batem com os offsets lidos pelo desassembly:
   `<>1__state` int `0x10`, `<>2__current` object `0x18`,
   `extraTimeToWait` float `0x20`, `stackTrace` string `0x28`,
   `condition` Func<Boolean> `0x30`, `<safeTimer>5__2` float `0x38`.
   Métodos de corpo vazio no Cpp2IL: `MoveNext()` (linha 291), `.ctor`
   (289), `Dispose` (303), `Reset` (300), ambos os `get_Current` (294,
   297). `WaitFor()` (linhas 425–426) com
   `[IteratorStateMachine(typeof(<WaitFor>d__5))]`, assinatura
   `public static IEnumerator WaitFor(Func<Boolean> condition, string
   stackTrace, float extraTimeToWait = 0)`.
   **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
   (grep: 0/0). O que ele **não** mostra: nenhum byte de MoveNext, nenhum
   valor de estado, nenhuma ordem de espera, nenhum comportamento de
   término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
   factory/ctor, nenhuma evidência de que algo no jogo execute esta máquina.
5. **Busca de call sites (limitada)** — `evidence/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`)
   declara o seu próprio `WaitFor` (linhas 1815–1816, máquina
   `<WaitFor>d__58`, irmão 020013bd) mas não contém nenhuma chamada a
   `QAAutoPlayUtils.WaitFor` nem menção a `QAAutoPlayUtils`, e nenhum
   `StartCoroutine`. `evidence/QAAutoPlayWorld.cs` (1.954 bytes, SHA
   `d41c9e10faddb645b08eaf78d999447084bac0fbd940931eb8619d08eb1613a1`) não
   contém nenhuma ocorrência de `WaitFor` e nenhum `StartCoroutine`.
   Limite registrado: corpos Cpp2IL são vazios, então call sites não seriam
   visíveis nesses arquivos mesmo que existissem — a ausência não prova
   ausência de chamadores.
6. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
   `c1c36dfa…`, igual à base verificada pelo coordenador): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas; não
   modificado.
7. **Inputs externos** — HEAD checks nesta rodada: `out/recon/il2cpp/
   libil2cpp.so` 404, `out/recon/il2cpp/global-metadata.dat` 404,
   `out/recon/il2cpp/metadata_methods.jsonl` 404. **Divergência:** a spec
   diz que `libil2cpp.so` está "404 on main (not versioned)"; o caminho
   antigo continua 404, mas o arquivo ESTÁ na main em
   `il2cpp_in/libil2cpp.so` (HEAD 200; commit d59ef7f3, SHA b63661fa…,
   conforme a BASE_NOTE do lote). Não baixado nesta rodada (74 MB); sozinho
   ele não nomeia os alvos BL sem `metadata_methods.jsonl`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 73 instr., método, janela, calls | `evidence/020013cd.json` | `f48f29ef…` |
| Bytes da janela + desassembly capstone | `evidence/020013cd.bin` | `06ea9f59…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `evidence/QAAutoPlayUtils.cs` | `4736b274…` |
| Sem call site de WaitFor; sem StartCoroutine | `evidence/QAAutoPlayLevel.cs`, `evidence/QAAutoPlayWorld.cs` | `e0654096…` / `d41c9e10f…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `specs_batch-22.json` (entrada 020013cd) | re-verificado por download |
| Inputs externos 404 / libil2cpp.so em il2cpp_in | HEAD checks raw.githubusercontent.com | — |

SHAs dos inputs externos fixados (ausentes no caminho registrado):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`.

## A exclusão de escopo registrada

A fila registra disposição `excluded_reimplementation_scope_only` com o
motivo "Existing explicit QA/automation/lobby exclusion; retain inventory
and review dependencies", e o censo concorda
(`scope_disposition: excluded_reimplementation_scope_only`). A exclusão é
**consistente** com o medido: dono no namespace `PWC.QA.Autoplay`; entre os
alvos com nome só há engine/framework (`UnityEngine.Time`,
`System.String`, `UnityEngine.Debug`); os campos são só `Func<Boolean>`,
string e floats (nenhum tipo de jogo); o fluxo observado é um loop de espera
sobre uma condição do chamador com timeout e log — forma de helper de espera
de QA. Mas **não está provada**: os 5 alvos BL sem nome podem, pela evidência
disponível, ser qualquer coisa (U1), e o delegate invocado é fornecido pelo
chamador sem call site localizado (U2). A exclusão está documentada e é
plausível, não verificada; nenhum contrato semântico foi fabricado a partir
dela.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade dos 5 alvos BL sem nome (`0x1b886e8` x2, `0x1b88694`,
  `0x1b88980`, `0x1b8885c`). Resolve com: `metadata_methods.jsonl` +
  `global-metadata.dat` (`libil2cpp.so` já está no repo em `il2cpp_in/`).
- **U2** — quem chama `WaitFor()`, qual `Func<Boolean>` concreto é
  fornecido, e como a máquina é acionada. Resolve com: busca de call sites
  em todo o código + contrato do driver/scheduler.
- **U3** — caminho de condição nula sai da janela de inspeção em
  `0x21fcb78` (fallthrough para o exclusive stop `0x21fcb7c`); corpo
  completo não provado.
- **U4** — todo o lifecycle fora da janela de MoveNext: entrada/factory/
  ctor, estados/yields completos, término, erro, cancelamento, Dispose,
  Current, Reset, efeitos.
- **U5 — dependências T022/T023/T024/T025**: T024 pending sem reconciliação,
  T025 pending; T022/T023 não examinados. A certificação final depende
  deles; o trabalho delimitado **não** esperou a conclusão deles.
- **U6** — fronteira QA/autoplay: nenhum `StartCoroutine` nos três arquivos
  QA examinados; o namespace é observação de nome, não evidência de runtime.
  Nenhuma afirmação de que seja uma coroutine Unity em execução.
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` para nomear os 5 alvos
   BL sem nome; `libil2cpp.so` já está no repo em `il2cpp_in/` para os
   bytes dos callees (só leitura).
2. Busca de call sites de `QAAutoPlayUtils.WaitFor` em todo o código, para
   localizar os chamadores e o `Func<Boolean>` concreto, mais o contrato do
   driver/scheduler do enumerador retornado.
3. Janela de inspeção mais larga após `0x21fcb7c` (caminho de condição
   nula) ou prova de corpo completo.
4. Revisão independente deste veredito parcial, e depois da revisão futura
   completa quando U1/U2/U5 se resolverem.

## Divergências encontradas

**Uma:** a spec (e os `input_refs` da fila) afirma que `libil2cpp.so`
está "404 on main" em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo
continua 404, mas o arquivo está na main em `il2cpp_in/libil2cpp.so`
(HEAD 200; commit d59ef7f3, SHA b63661fa…, conforme a BASE_NOTE). A
afirmação de localização da spec está desatualizada; isso não muda o
veredito, porque `metadata_methods.jsonl` continua 404. Todo o resto
bateu: censo == spec (SHA, bytes, status); fila == spec (id, dono, máquina,
token, dependências, aceite); `.cs` do dono == dono/máquina do censo e da
fila, com SHA idêntico ao do piloto.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão registrada, não certifica lifecycle. Qualquer leitura futura que
  trate os 10 taken / o fluxo medido como contrato de lifecycle completo
  contradiz a evidência registrada aqui (janela limitada, corpo incompleto,
  U3/U4).
- O veredito partial mantém o filho pending; a re-revisão deve começar por
  U1 (nomes dos 5 BL) e U2 (call sites de `WaitFor`).
