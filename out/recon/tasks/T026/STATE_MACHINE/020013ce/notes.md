# Notas — T026/STATE_MACHINE/020013ce (filho 2/5 do lote 22)

Máquina: `<WaitForGameObject>d__7`, typedef 5068, token `0x020013ce`,
dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — a exclusão registrada é consistente com a evidência
medida, mas a prova de que ela não esconde dependência exigida NÃO fecha.**
Sete alvos BL não têm nome sem `metadata_methods.jsonl` (U1), o callee
`ShouldConsiderObject` tem o corpo não examinado e a sobrecarga não
confirmada (U2), e a função de início é privada sem chamador localizado
(U3). Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `evidence/020013ce.json` (20.432 bytes, SHA
   `3a5b6be391e7504d89133428e1dbe637231f175f13f9b634216f490b9c2540b6`,
   baixado da main e re-verificado contra a spec): status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28836, token `0x060070a5`, rid 28837, slot 6,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fcbc8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x21fcbc8–0x21fcd24`, 348 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x21fcd24`,
   `.bin` em `out/recon/t026-flow-census/020013ce.bin`. O "bytes: 348" da
   spec é a contagem de bytes da inspeção, não o tamanho do JSON (20.432).
2. **Bin + desassembly independente** — `evidence/020013ce.bin` (348 bytes,
   SHA `cbb7a2ea37083947ba3331a69bbdec2c4ab54fc9d4658e51158222c4f4b100d1`,
   re-verificado contra `inspection.sha256`), desmontado com capstone 5.0.7.
   Cruzamento exato com o censo: 87 instruções; conjunto de endereços
   alcançáveis idêntico (0 no censo sem desmontar, 0 desmontado fora do
   censo); 13 taken strict (RET nomeado à parte, nunca contado como taken);
   12 sites BL idênticos aos `calls` do censo.
   - Taken (13): sites `0x21fcbe0`, `0x21fcc18`, `0x21fcc1c`, `0x21fcc3c`,
     `0x21fcc54`, `0x21fcc5c`, `0x21fcc84`, `0x21fcc98`, `0x21fccb4`,
     `0x21fcccc`, `0x21fcce4`, `0x21fccf0`, `0x21fcd20`. RET: `0x21fcd04`
     (1, separado).
   - Fluxo medido: entrada carrega um flag de init de classe e faz três BL
     para `0x1b886e8` com ponteiros de classe carregados. Dispatch lê o int
     no offset de campo `0x10` (`<>1__state`): valor 1 vai ao caminho do
     timer; qualquer outro valor diferente de zero vai ao retorno false;
     valor 0 inicializa o estado em -1 e checa o campo `GameObject` em
     offset `0x20` por nulo via `UnityEngine.Object.op_Equality`: se nulo,
     retorna false; senão zera o float em `0x28` (`<safeTimer>5__2`) e cai
     na checagem de `ShouldConsiderObject`. Caminho do timer (estado 1):
     carrega `<safeTimer>5__2`, chama `UnityEngine.Time.get_deltaTime`,
     acumula e grava; enquanto o acumulado for <= 1.0, re-checa o
     `GameObject` por nulo via `op_Equality` e vai à checagem de
     `ShouldConsiderObject`; quando passa de 1.0, chama
     `UnityEngine.Debug.Log` e retorna false. Checagem de
     `ShouldConsiderObject`: chama
     `PWC.QA.Autoplay.QAAutoPlayUtils.ShouldConsiderObject` com o campo
     `GameObject`; resultado false retorna false; resultado true zera
     `<>2__current` (offset `0x18`), faz BL `0x1b88694`, põe o retorno em 1
     e retorna via RET em `0x21fcd04`.
   - Chamadas com nome (metadata_targets do censo, verbatim):
     `UnityEngine.Object.op_Equality` (`0x3ccb8d8`, 2 sites),
     `UnityEngine.Time.get_deltaTime` (`0x3cd1b3c`),
     `UnityEngine.Debug.Log` (`0x3ca5578`) e
     `PWC.QA.Autoplay.QAAutoPlayUtils.ShouldConsiderObject` (`0x21fb478`,
     Assembly-CSharp) — engine + helper QA do mesmo dono, nenhum namespace
     de jogo. Sem nome (metadata_targets []): BL `0x1b886e8` (3 sites), BL
     `0x1b8885c` (3 sites), BL `0x1b88694` (1 site).
3. **file_offset** — delta `0x4000` re-derivado dos metadata_targets DO
   PRÓPRIO filho: op_Equality `0x3ccb8d8` vs `0x3cc78d8`,
   ShouldConsiderObject `0x21fb478` vs `0x21f7478`, get_deltaTime
   `0x3cd1b3c` vs `0x3ccdb3c`, Log `0x3ca5578` vs `0x3ca1578`. MoveNext:
   vaddr `0x21fcbc8` → file_offset `0x21f8bc8`. Os file_offsets dos 7 BL sem
   nome foram derivados aplicando o delta e estão sinalizados como tal no
   `result.json` (não são pinned por metadados).
4. **.cs do dono — EXISTE e foi lido** — `evidence/QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274fb8fde52be6a133584f3e086fbcc370cc884236cd4fad9d967410e71`,
   cópia do arquivo verificado no filho 020013cd — mesmo SHA).
   Classe `private sealed class <WaitForGameObject>d__7 :
   IEnumerator<Object>, IEnumerator, IDisposable` (linhas 308–345). Campos
   com offsets recuperados, que batem com os offsets lidos pelo desassembly:
   `<>1__state` int `0x10`, `<>2__current` object `0x18`, `gameObject`
   GameObject `0x20`, `<safeTimer>5__2` float `0x28`. Métodos de corpo vazio
   no Cpp2IL: `MoveNext()` (linha 331), `.ctor` (328), `Dispose` (343),
   `Reset` (340), ambos os `get_Current` (334, 337).
   `WaitForGameObject()` (linhas 428–429) com
   `[IteratorStateMachine(typeof(<WaitForGameObject>d__7))]`, assinatura
   `private static IEnumerator WaitForGameObject(GameObject gameObject)`.
   `ShouldConsiderObject` aparece em DUAS sobrecargas (linhas 419 e 421):
   `public static bool ShouldConsiderObject(GameObject gameObject)` e
   `public static bool ShouldConsiderObject(MonoBehaviour monoBehaviour)` —
   o censo fixa o callee por def idx 28779 / token `0x0600706c`, mas qual
   sobrecarga é essa não se confirma só pelo `.cs`. **Nenhuma menção a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0/0,
   verificado no filho 020013cd). Nenhuma chamada a `WaitForGameObject`
   aparece no arquivo (só a declaração da classe linha 308, o ctor 328 e a
   função de início 428–429). O que ele **não** mostra: nenhum byte de
   MoveNext, nenhum valor de estado, nenhuma ordem de espera, nenhum
   comportamento de término/erro/cancelamento/Dispose/Current/Reset, nenhum
   byte de factory/ctor, nenhuma evidência de que algo no jogo execute esta
   máquina.
5. **Busca de call sites (limitada)** — os arquivos QA vizinhos
   (`QAAutoPlayLevel.cs`, `QAAutoPlayWorld.cs`, verificados no filho
   020013cd) não contêm nenhuma chamada a `WaitForGameObject` nem menção a
   `QAAutoPlayUtils`, e nenhum `StartCoroutine`. Limite registrado: corpos
   Cpp2IL são vazios, então call sites não seriam visíveis nesses arquivos
   mesmo que existissem — a ausência não prova ausência de chamadores.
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
   conforme a BASE_NOTE do lote). Não baixado nesta rodada (74 MB); sozinho
   ele não nomeia os alvos BL sem `metadata_methods.jsonl`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 87 instr., método, janela, calls | `evidence/020013ce.json` | `3a5b6be3…` |
| Bytes da janela + desassembly capstone | `evidence/020013ce.bin` | `cbb7a2ea…` |
| Classe/campos/métodos Cpp2IL, linhas; sobrecargas ShouldConsiderObject | `evidence/QAAutoPlayUtils.cs` | `4736b274…` |
| Sem call site de WaitForGameObject; sem StartCoroutine | `QAAutoPlayLevel.cs`, `QAAutoPlayWorld.cs` (filho 020013cd) | `e0654096…` / `d41c9e10f…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `specs_batch-22.json` (entrada 020013ce) | re-verificado por download |
| Inputs externos 404 / libil2cpp.so em il2cpp_in | HEAD checks raw.githubusercontent.com (filho 020013cd) | — |

SHAs dos inputs externos fixados (ausentes no caminho registrado):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`.

## A exclusão de escopo registrada

A fila registra disposição `excluded_reimplementation_scope_only` com o
motivo "Existing explicit QA/automation/lobby exclusion; retain inventory
and review dependencies", e o censo concorda
(`scope_disposition: excluded_reimplementation_scope_only`). A exclusão é
**consistente** com o medido: dono no namespace `PWC.QA.Autoplay`; entre os
alvos com nome só há engine (`UnityEngine.Object`, `UnityEngine.Time`,
`UnityEngine.Debug`) e o helper QA do mesmo dono (`ShouldConsiderObject`);
os campos são só um `GameObject` da Unity e floats (nenhum tipo de jogo); o
fluxo observado é um loop de espera pela presença de um GameObject com
timeout e log — forma de helper de espera de QA. Mas **não está provada**:
os 7 alvos BL sem nome podem, pela evidência disponível, ser qualquer coisa
(U1); o callee `ShouldConsiderObject` tem o corpo não examinado e a
sobrecarga não confirmada (U2); a função de início é privada sem chamador
localizado (U3). A exclusão está documentada e é plausível, não verificada;
nenhum contrato semântico foi fabricado a partir dela.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade dos 7 alvos BL sem nome (`0x1b886e8` x3, `0x1b8885c`
  x3, `0x1b88694`). Resolve com: `metadata_methods.jsonl` +
  `global-metadata.dat` (`libil2cpp.so` já está no repo em `il2cpp_in/`).
- **U2** — qual sobrecarga de `ShouldConsiderObject` é chamada, o que ela
  faz, e se algo que ela chama alcança código de jogo. Resolve com:
  desassembly da janela do callee (vaddr `0x21fb478`) + mapeamento da
  sobrecarga pelos metadados.
- **U3** — quem chama `WaitForGameObject()` (privada, sem chamador visível
  nos três arquivos QA) e como a máquina é acionada. Resolve com: busca de
  call sites em todo o código + contrato do driver/scheduler.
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

1. `metadata_methods.jsonl` + `global-metadata.dat` para nomear os 7 alvos
   BL sem nome; `libil2cpp.so` já está no repo em `il2cpp_in/` para os
   bytes dos callees (só leitura).
2. Desassembly da janela de `ShouldConsiderObject` (vaddr `0x21fb478`,
   file_offset `0x21f7478`) + mapeamento da sobrecarga, para fechar a cadeia
   de callees.
3. Busca de call sites de `QAAutoPlayUtils.WaitForGameObject` em todo o
   código, para localizar os chamadores e o contrato do driver/scheduler.
4. Revisão independente deste veredito parcial, e depois da revisão futura
   completa quando U1/U2/U3/U5 se resolverem.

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
  trate os 13 taken / o fluxo medido como contrato de lifecycle completo
  contradiz a evidência registrada aqui (janela limitada, corpo incompleto,
  U4).
- O veredito partial mantém o filho pending; a re-revisão deve começar por
  U1 (nomes dos 7 BL) e U2 (janela de `ShouldConsiderObject`).
