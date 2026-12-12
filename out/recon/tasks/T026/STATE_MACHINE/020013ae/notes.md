# Notas — T026/STATE_MACHINE/020013ae (filho 1/5 do lote 21)

Máquina: `<DragTo>d__54`, typedef 5036, token `0x020013ae`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) aberta, não mergeada — base inalterada.

**Este filho é um VEREDITO DE REVISÃO DE EXCLUSÃO, não um contrato de
lifecycle.** Recomendação: `accept_exclusion_record`. Nenhum estado,
transição, efeito ou semântica de yield foi fabricado: o aceite do pai
como certificação de lifecycle NÃO está atendido por este registro, e o
que está documentado é só a revisão da exclusão sobre a janela medida
de MoveNext + o `.cs` do dono.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013ae.json` (12.842 bytes,
   SHA `b6ca881999f9c445c392eb9763cf4d9efff5db344a023bddbe18415dfa937771`,
   re-verificado contra a spec antes do uso — bate). Status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28651, token `0x06006fec`, rid 28652,
   slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21f53c0`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   início `0x21f53c0`, fim exclusivo `0x21f5490`, 208 bytes, `capped:
   false`, `complete_body_proven: false`, `next_metadata_start:
   0x21f5490`. 52 instruções alcançáveis.
2. **Bin do censo** — `out/recon/t026-flow-census/020013ae.bin` (208 bytes,
   SHA `83d556c5e34ea9645878259fb3ba388cbc5544ad7f799bdc4e38bf90443a482f`,
   re-verificado contra `inspection.sha256` antes de desmontar — bate).
   Desmontado com capstone 5.0.7 (independente): as 52 instruções
   reproduzem exatamente os 52 endereços alcançáveis do censo, e cada
   `BL` do desassembly bate com o alvo do censo. Contagem estrita:
   8 taken (sites `0x21f53d4`, `0x21f53f4`, `0x21f53f8`, `0x21f5418`,
   `0x21f5430`, `0x21f5438`, `0x21f5448`, `0x21f5450`) e 1 RET
   (`0x21f5488`), RET nomeado separadamente, nunca contado como taken.
3. **Desassembly (resumo)** — Prólogo salva x30/x20/x19; guarda de
   init estático (ldrb/tbnz em `0x21f53cc`/`0x21f53d4`) chama o stub
   de runtime `0x1b886e8` uma vez. Despacho de estado lê o campo
   `[x19, #0x10]` (`<>1__state`): estado 1 vai para `0x21f543c`
   (retorna falso, estado = -1); qualquer outro estado diferente de
   zero vai para `0x21f5434` (retorna falso); estado 0 continua, põe
   estado = -1, carrega o campo `[x19, #0x20]` (monoBehaviour) e, salvo
   flag em `[x0, #0xe0]`, chama o stub `0x1b8885c`.
   `UnityEngine.Object.op_Equality(monoBehaviour, null, null)` em
   `0x21f542c`: se igual, continua em `0x21f544c`; senão retorna falso.
   Em `0x21f544c` o monoBehaviour é recarregado; se nulo, chama o stub
   `0x1b88980` em `0x21f548c` (fallthrough para além do fim da janela,
   `0x21f5490`). Senão `UnityEngine.Component.get_gameObject` em
   `0x21f5458`, floats s0/s1 de `[x19, #0x28]` (destination Vector2) e
   s2 de `[x19, #0x30]` (durationInTarget), depois `BL` para
   `PWC.QA.Autoplay.QAAutoPlayUtils.DragGameObjectTo` em `0x21f5464`
   (alvo `0x21f5490` = `next_metadata_start`, imediatamente após esta
   janela); o IEnumerator retornado é guardado em `[x19, #0x18]`
   (`<>2__current`), depois `BL` para o stub `0x1b88694`, valor 1 é
   escrito e guardado em `[x19, #-8]`, e o único RET em `0x21f5488`
   retorna. Nenhuma semântica de estado/yield, término, erro,
   cancelamento, Dispose, Current ou Reset é afirmada: a janela é um
   limite de inspeção (`complete_body_proven: false`) e o sentido do
   caminho de retorno verdadeiro não foi resolvido semanticamente.
4. **Chamadas (7 BL, todas no segmento executável do .so)**:
   - `0x21f53e0` → `0x1b886e8` (sem metadados; stub de runtime, ver 5)
   - `0x21f541c` → `0x1b8885c` (sem metadados; entrada de jump table, ver 5)
   - `0x21f542c` → `0x3ccb8d8` `UnityEngine.Object.op_Equality`
     (UnityEngine.CoreModule.dll, token `0x060007c6`, def idx 87070)
   - `0x21f5458` → `0x3cc84e4` `UnityEngine.Component.get_gameObject`
     (UnityEngine.CoreModule.dll, token `0x060006e7`, def idx 86847)
   - `0x21f5464` → `0x21f5490`
     `PWC.QA.Autoplay.QAAutoPlayUtils.DragGameObjectTo`
     (Assembly-CSharp.dll, token `0x06007065`, def idx 28772, 3 params)
   - `0x21f5474` → `0x1b88694` (sem metadados; stub de runtime, ver 5)
   - `0x21f548c` → `0x1b88980` (sem metadados; stub de runtime, ver 5)
5. **Alvos BL sem metadados — resolvidos no .so do repo** — O
   `libil2cpp.so` em `il2cpp_in/libil2cpp.so` foi baixado uma vez para o
   lote (74.680.624 bytes, SHA `b63661fa…` verificado, só leitura) e os
   4 alvos foram desmontados no offset `vaddr − 0x4000` (delta do
   segmento executável ELF, confirmado de forma independente):
   `0x1b886e8`: stub de 5 instruções (`str x30`; `BL 0x1bc8270`;
   `dmb ish`; `ldr x30`; `RET`) — forma de guarda de init estático.
   `0x1b8885c`: entrada de jump table (instruções `B` consecutivas de
   4 bytes em `0x1b8885c`/`0x1b88860`/`0x1b88864`/`0x1b88868`/`0x1b8886c`)
   cuja primeira entrada salta para `0x1bbd2d8`. `0x1b88694`: stub de
   uma instrução (`B 0x1b7edbc`). `0x1b88980`: stub curto (loop
   ldaxr/stlxr, `dmb ish`) com saltos para a região de runtime. Todos
   os primeiros alvos de salto (`0x1bc8270`, `0x1bbd2d8`, `0x1b7edbc`,
   região `0x1b48f78`) estão na região de runtime do .so
   (`0x1b4xxxx`–`0x1bdxxxx`), não na faixa de métodos Assembly-CSharp
   (`0x21fxxxx`) nem na de métodos UnityEngine (`0x3ccxxxx`); nenhum
   stub salta para um método de jogo identificado por metadados. Os
   stubs são identificados por forma e endereço apenas — os nomes de
   metadados exigiriam `metadata_methods.jsonl` (404, ver U2).
6. **file_offset (re-derivado dos metadata_targets do próprio filho)**
   — Os 3 alvos com metadados concordam em delta `0x4000`
   (`op_Equality` `0x3ccb8d8`/`0x3cc78d8`, `get_gameObject`
   `0x3cc84e4`/`0x3cc44e4`, `DragGameObjectTo` `0x21f5490`/`0x21f1490`).
   O segmento executável ELF confirma o mesmo delta `0x4000`
   (vaddr `0x1914d6c` − offset `0x1910d6c`). `methods.move`:
   MoveNext vaddr `0x21f53c0`, file_offset `0x21f13c0`. Chamadas com
   file_offset: `0x21f53e0`→`0x1b846e8`, `0x21f541c`→`0x1b8485c`,
   `0x21f542c`→`0x3cc78d8`, `0x21f5458`→`0x3cc44e4`,
   `0x21f5464`→`0x21f1490`, `0x21f5474`→`0x1b84694`,
   `0x21f548c`→`0x1b84980` (ver `result.json`, `flow_census.calls`).
7. **.cs do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs`
   (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   1.819 linhas, baixado da main nesta rodada). O que ele mostra:
   - Classe `private sealed class <DragTo>d__54 : IEnumerator<Object>,
     IEnumerator, IDisposable` (linhas 1018–1055).
   - Campos com offsets RECUPERADOS, que concordam com o desassembly:
     `<>1__state` (`int`, 0x10, linha 1020), `<>2__current` (`object`,
     0x18, linha 1021), `monoBehaviour` (`MonoBehaviour`, 0x20, linha
     1022), `destination` (`Vector2`, 0x28, linha 1023),
     `durationInTarget` (`float`, 0x30, linha 1024).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 1041),
     ambos os `get_Current` (1044, 1047), `Reset` (1050), `Dispose`
     (1053); o ctor aparece escrito com o nome da classe
     (`public <DragTo>d__54(int <>1__state) { }`, linha 1039), também
     vazio.
   - `DragTo()` (linhas 1732–1733) com
     `[IteratorStateMachine(typeof(<DragTo>d__54))]`, assinatura
     `private IEnumerator DragTo(MonoBehaviour monoBehaviour, Vector2
     destination, float durationInTarget = 0) { }`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o
     arquivo** (grep: 0 ocorrências) e o único uso do nome `DragTo`
     no arquivo é a própria declaração (linha 1733) — nada mostra
     como, ou se, a máquina é acionada, nem por código de jogo.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor
     de estado, nenhuma ordem de yield, nenhum comportamento de
     término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
     factory/ctor, nenhuma evidência de que algo no jogo execute esta
     máquina. A função de início sozinha NÃO certifica a coroutine.
8. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.
9. **Entradas externas** — `out/recon/il2cpp/global-metadata.dat`:
   404 (confirmado por tentativa de leitura). `out/recon/il2cpp/
   metadata_methods.jsonl`: 404 (confirmado).
   `out/recon/il2cpp/libil2cpp.so`: 404 (confirmado) — ver divergência
   D1. `il2cpp_in/libil2cpp.so`: 200, SHA verificado (ver D1).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, método, janela, chamadas, arestas | `out/recon/t026-flow-census/020013ae.json` | `b6ca8819…` |
| Bytes da janela + desassembly | `out/recon/t026-flow-census/020013ae.bin` | `83d556c5…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Autoplay/QAAutoPlayLevel.cs` | `e0654096…` |
| Stubs dos 4 BL sem metadados; delta ELF 0x4000 | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | ver `result.json` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | ver `result.json` |
| Base rev 2210, HEAD 5b583264, PR #204 aberta | `batch-20-24/BASE_NOTE.md` | — |

## A checagem central (dependência requerida oculta)

(a) Os callees alcançam código de jogo? Não, na janela medida: os
únicos nomes são UnityEngine (`op_Equality`, `get_gameObject`) e QA
(`DragGameObjectTo`, `PWC.QA.Autoplay.QAAutoPlayUtils`). Nenhum método
Assembly-CSharp fora de QA aparece. Os 4 BL sem metadados caem em stubs
de runtime dentro do .so, sem salto para método de jogo identificado.
(b) A máquina é acionada por código de jogo ou só pelo harness de QA?
Nada no arquivo do dono mostra acionamento por código de jogo: sem
`StartCoroutine`, sem chamador de `DragTo` no arquivo. Quem a aciona
não foi provado a partir deste arquivo (ver U4); o plausível são
máquinas irmãs de QA no mesmo arquivo, mas isso não foi medido aqui.
(c) Tipos/campos compartilhados com sistemas de jogo? Não: os campos
são `MonoBehaviour`, `Vector2` e `float` — tipos de engine, sem tipo
de sistema de jogo. (d) O motivo de exclusão bate com bytes + `.cs`?
Sim: uma coroutine de autoplay de QA que arrasta um MonoBehaviour
para um destino, cujo único trabalho é uma checagem nula/UnityEngine
mais uma chamada ao utilitário de drag de QA. Prova registrada como
`PROVEN`, limitada à janela medida de MoveNext e ao arquivo do dono;
os resíduos estão em U1/U2/U5/U6 e não mudam a fronteira QA/jogo
estabelecida pelos callees diretos medidos.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — dependências T022/T023/T024/T025 (T024 sem reconciliação,
  T025 parcial; não examinados nesta rodada).
- **U2** — nomes de metadados e papéis exatos dos 4 BL sem metadados
  (identificação por forma/endereço apenas). Resolve com:
  `metadata_methods.jsonl` (404, só no PC/Drive).
- **U3** — todo o comportamento de lifecycle além da janela medida
  (entrada, estados, yields, término, erro, cancelamento, Dispose,
  Current, Reset). Janela é limite de inspeção
  (`complete_body_proven: false`).
- **U4** — entrada/factory/ctor: `DragTo()` tem o atributo
  `[IteratorStateMachine]`, mas o corpo é vazio e não há
  `StartCoroutine` nem chamador no arquivo; a função de início
  sozinha não certificaria a coroutine mesmo se medida.
- **U5** — callees transitivos de `DragGameObjectTo` (só a identidade
  é conhecida; o corpo não foi desmontado nesta rodada).
- **U6** — semântica de valores dos campos (destination/duration,
  o que o store em `[x19, #-8]` representa, o sentido temporal do
  caminho de retorno verdadeiro).
- **U7** — cobertura global: este registro cobre exatamente 1 máquina.

## Divergências encontradas

- **D1 — `libil2cpp.so` presente no repo, spec desatualizada.** A spec
  diz "404 on main" em `out/recon/il2cpp/libil2cpp.so`. Esse caminho
  É 404 (confirmado), mas o mesmo arquivo ESTÁ no repo em
  `il2cpp_in/libil2cpp.so` (commit d59ef7f3, 200 on main, SHA
  `b63661fa…`, 74.680.624 bytes, verificado). A afirmação da spec está
  desatualizada como afirmação sobre a presença do arquivo no repo;
  vale só para o caminho antigo. Efeito: o .so estava disponível
  só-leitura e foi usado para resolver os 4 BL sem metadados e
  confirmar o delta `0x4000` a partir dos segmentos ELF.
  `global-metadata.dat` e `metadata_methods.jsonl` continuam ausentes
  (404 confirmados).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  deste filho depende dela.
- O aceite do pai como certificação de lifecycle **não** está atendido
  por este registro: ele revê a exclusão, não certifica lifecycle.
  Qualquer leitura futura que trate este veredito como contrato de
  lifecycle contradiz a evidência registrada aqui.
- A prova de `hidden_dependency_proof: PROVEN` é limitada à janela
  medida de MoveNext e ao arquivo do dono; os resíduos (U1/U2/U5)
  estão explícitos para re-checagem quando T024/T025 forem
  reconciliados ou `metadata_methods.jsonl` estiver disponível.
