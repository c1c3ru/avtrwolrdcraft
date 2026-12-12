# Notas — T026/STATE_MACHINE/020013b3 (filho 1/5 do lote 21)

Máquina: `<DropVisibleLevelItemsFromTopToBottom>d__41`, typedef 5041, token
`0x020013b3`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO de revisão da exclusão registrada, não um contrato
de lifecycle.** Nenhum estado, transição, efeito ou comportamento semântico
foi fabricado: só o fluxo observado nos bytes de MoveNext (desassembly
independente com capstone), a forma do `.cs` do dono e a varredura de
chamadores são registrados. Veredito: **accept_exclusion_record**,
hidden_dependency_proof **PROVEN** dentro do limite de evidência declarado
(checks a–d no `result.json`).

## O que foi medido (nesta rodada)

1. **Censo** — `batch-21/evidence/020013b3.json` (37.833 bytes, SHA
   `135c32103c5449e1008fe13b493d1280f1df5e31359ed8c58fca4c51527b2417`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28681, token `0x0600700a`, rid 28682, slot 6,
   flags 481, `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, `vaddr: 0x21f7ad8`, `body_status:
   UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f7ad8..0x21f7da4`
   (716 bytes, SHA `afc3d66e…`, `next_metadata_start: 0x21f7da4`, `capped:
   false`, `complete_body_proven: false`). 179 instruções alcançáveis.
2. **`.bin` + desassembly independente** — `batch-21/evidence/020013b3.bin`
   (716 bytes, SHA `afc3d66eccc2a94a4c26ae2ca3c50c0a657aabac6d175098193bae77f8271034`
   = inspection.sha256): desmontado com capstone 5.0.7 (ferramenta de sistema,
   não código do repo). Conferência: **179/179 endereços, 19/19 chamadas,
   19 taken edges, 1 RET** (0x21f7d9c, nomeado separadamente, nunca contado
   como taken). Desassembly salvo em `020013b3/move-next.asm.txt`.
   Fluxo observado: guarda de init de classe; dispatch por estado em `+0x10`
   (estado 1 → bloco do contador em 0x21f7bf4; qualquer outro estado exceto 0
   → retorno falso em 0x21f7d48); estado 0 lê `Camera.main` e
   `GetCameraBounds`, guarda os limites e zera o contador; estado 1
   incrementa o contador e retorna falso ao atingir 10; o laço lê os itens
   visíveis (`GetVisibleLevelItems`), verifica nulo/ativo de cada item e
   chama `DragLevelItemTo` + `StartCoroutine` sobre o item; um único yield:
   `WaitForSeconds` 1.5f guardado em Current (`+0x18`) com write barrier,
   estado 1, retorno verdadeiro.
3. **Chamadas (19)** — 8 com alvo de metadados (delta `0x4000` em 8/8, ver
   item 7): `Camera.get_main`, `PWCUtils.GetCameraBounds` (namespace PWC,
   fora de QA), `QAAutoPlayLevel.GetVisibleLevelItems`,
   `Object.op_Equality`, `Behaviour.get_isActiveAndEnabled`,
   `QAAutoPlayLevel.DragLevelItemTo` (irmão 020013aa, também excluído),
   `MonoBehaviour.StartCoroutine`, `WaitForSeconds..ctor`. Sem alvo: 4×
   init helper `0x1b886e8`, 2× `0x1b8885c`, write barrier `0x1b88694`, alloc
   `0x1b88970`, throw helpers `0x1b88980`/`0x1b88988`, e `0x24a8f90`
   (formato de helper genérico de coleção, não identificado — U5).
4. **`.cs` do dono — EXISTE e foi lido** —
   `batch-21/evidence/QAAutoPlayLevel.cs` (56.562 bytes, SHA
   `e065409612cc19a10af7f4f67b621e79a14fcbc1edb10d2b9cd3d8ffe3d585af`,
   1819 linhas, baixado da main). O que ele mostra:
   - Classe `private sealed class <DropVisibleLevelItemsFromTopToBottom>d__41
     : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 1230–1268).
   - Campos com offsets recuperados: `<>1__state` int 0x10 (1232),
     `<>2__current` object 0x18 (1233), `<>4__this` QAAutoPlayLevel 0x20
     (1234), `maxItems` int 0x28 (1235), `<cameraBounds>5__2` Bounds 0x2C
     (1236), `<m>5__3` int 0x44 (1237). **Os seis offsets batem com os
     bytes de MoveNext** (estado, Current, this, maxItems como limite,
     Bounds de 16 bytes, contador).
   - Métodos com corpo vazio no Cpp2IL: `.ctor` (1252), `MoveNext()` (1254),
     ambos os `get_Current` (1257, 1260), `Reset` (1263), `Dispose` (1266).
   - Função de início `DropVisibleLevelItemsFromTopToBottom(int maxItems =
     2147483647)` (linhas 1747–1748), **private**, com
     `[IteratorStateMachine(...)]`.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
     (grep: 0 ocorrências) — nada no `.cs` mostra como a máquina é acionada;
     o `StartCoroutine` visto nos bytes (0x21f7d34) é chamado de dentro da
     própria máquina, não pela função de início.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de espera, nenhum comportamento de
     término/erro/cancelamento/Dispose/Current/Reset, nenhum byte de
     factory/ctor, nenhum chamador da função de início (corpos vazios).
   - `QAAutoPlayLevel` é `public class` sem classe base (linha 3) — **não**
     é MonoBehaviour: o Unity não a aciona via Awake/Start/Update; algo
     precisa instanciá-la e chamar o público `RunGeneral()` (linha 1804).
     Quem chama `RunGeneral()` é desconhecido (U7).
5. **Fila (rev 2210)** — registro do filho lido em
   `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas; não
   modificado.
6. **Lista de coroutines (T032)** — `batch-21/evidence/coroutines.jsonl`
   (87.603 bytes, SHA `cd2f04fb…` = input_ref da fila, 437 registros), linha
   252: este filho, `vaddr: 0x21f7ad8`, `bytes: 716`, `wait_calls: []`,
   `callee_count: 3`. O `callee_count` 3 não bate com nenhuma contagem
   derivada aqui (19 sites BL, 8 callees nomeados, 15 alvos distintos);
   sua base de contagem não é definida no arquivo — citado verbatim, não
   usado como evidência (D2).
7. **file_offset** — re-derivado dos `metadata_targets` do censo DO PRÓPRIO
   filho: 8/8 em delta `0x4000` (vaddr − file_offset). `methods.move`
   file_offset `0x21f3ad8`; cada `calls[]` com alvo de metadados traz seu
   file_offset. Confirmação independente: 16 bytes no file offset
   `0x21f3ad8` de `il2cpp_in/libil2cpp.so` (in-repo) são **idênticos** aos
   16 primeiros bytes do `.bin` do censo — o `.so` in-repo é o mesmo build
   do qual o censo foi extraído. `.rodata` float em `0xb2fe00` (usado em
   0x21f7bb8) resolve para 0.9f, consistente com o imediato `0x3f666666`
   calculado no código.
8. **Varredura de chamadores** — os censos dos 35 filhos T026 de
   `QAAutoPlayLevel` (tokens `0x0200139b`–`0x020013bd`, de `tasks_main.json`)
   foram baixados da main e pesquisados por `metadata_targets` que nomeiem
   qualquer uma das 5 funções de início deste lote. Resultado: **nenhum
   censo nomeia `DropVisibleLevelItemsFromTopToBottom` como alvo de
   chamada**. Os únicos acertos da varredura inteira são 0200139e
   `<ClickOnLevelChanger>d__20` chamando `FocusOnClickOn` (filho 020013b5),
   sites 0x21f28cc e 0x21f2958. Ressalva: o censo só lista chamadas do seu
   conjunto alcançável, e métodos não-iteradores não têm censo; a varredura
   sozinha não fecha a questão — o que fecha é o modificador `private`
   (check b).
9. **Orquestrador `RunGeneralCoroutine` (020013bc)** — censo + `.bin`
   baixados como evidência de chamador para o check (b). O censo dele é
   fraco (55/440 instruções alcançáveis, só 10 chamadas de init helper).
   Desassembly independente da janela inteira (1760 bytes, 440 instruções,
   `.bin` SHA `3e154a8c…` = inspection.sha256): 14 alvos BL na região
   `0x21efxxx`–`0x21fxxxx` de métodos QA (factories de iteradores que ele
   encadeia) + `StartCoroutine` em 0x21f9794. Nenhum dos 14 é um endereço de
   factory conhecido nesta rodada (`DragLevelItemTo` 0x21f0770,
   `FocusOnClickOn` 0x21ef76c, `GetVisibleLevelItems` 0x21effb8); as
   factories não são nomeáveis sem `metadata_methods.jsonl`, então se este
   filho está entre os 14 é desconhecido (U7). Os 14 são, por construção,
   chamadas dentro da classe QA.

## A checagem central (a)–(d)

- **(a) Callees alcançam código de jogo?** Sim, um utilitário de jogo
  (`PWCUtils.GetCameraBounds`) e APIs Unity — mas na direção QA→jogo: são
  dependências DESTA máquina excluída, não do jogo. Excluir o chamador não
  esconde o chamado, que existe independentemente sob seu próprio tipo
  (`PWCUtils`). Nenhum callee é uma máquina de estado de jogo exigida, e
  nenhum código de jogo só é alcançável por esta máquina. Fecha.
- **(b) Acionada por código de jogo ou só pelo harness de QA?** Só pelo
  harness, tanto quanto a evidência alcança: a função de início é `private`
  (linha 1748) numa classe QA — nenhum código de jogo fora de
  `QAAutoPlayLevel` pode chamá-la (controle de acesso C#, verificado no
  `.cs`). A varredura de 35 censos não achou nenhum chamador; os únicos
  acionamentos identificados no lote são QA→QA. Resta U7 (quem chama o
  público `RunGeneral()`), que é uma incógnita do ponto de entrada do
  harness, não desta máquina: qualquer acionamento precisa passar pela
  função de início privada. Fecha.
- **(c) Tipos/campos compartilhados com sistemas de jogo?** Campos são
  locais da máquina + referência ao dono QA + `Bounds` (tipo valor Unity)
  + contadores; a máquina LÊ objetos de jogo (itens visíveis, limites da
  câmera) e os ACIONA (`StartCoroutine` nos itens), mas não possui estado
  mutável compartilhado de jogo, e o jogo não depende dela. Fecha.
- **(d) O motivo de exclusão bate com bytes + `.cs`?** Sim: namespace
  `PWC.QA.Autoplay`, iterador gerado pelo compilador, e o MoveNext medido é
  automação de drag de QA (limites da câmera, itens visíveis, arrastar cada
  item de cima para baixo, no máximo 10 passagens, esperas de 1.5s). Fecha.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 716 B, 179 instr., método, janela | `batch-21/evidence/020013b3.json` | `135c3210…` |
| Bytes MoveNext + desassembly (179/179, 19/19, 19 taken, 1 RET) | `batch-21/evidence/020013b3.bin` | `afc3d66e…` |
| Classe/campos/métodos Cpp2IL, linhas; função de início private; 0 StartCoroutine | `batch-21/evidence/QAAutoPlayLevel.cs` | `e0654096…` |
| vaddr/bytes; `callee_count` 3 (D2) | `batch-21/evidence/coroutines.jsonl` (linha 252) | `cd2f04fb…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | `fd47d6cd…` |
| Varredura: 0 acertos p/ este filho; 2 p/ 020013b5 | `batch-21/evidence/callers-sweep/*.json` (35 arquivos) | — |
| Orquestrador: 14 factories QA + StartCoroutine | `batch-21/evidence/020013bc.bin` / `.json` | `3e154a8c…` / `56f7b761…` |
| `.so` in-repo = mesmo build do censo; float 0.9f | `il2cpp_in/libil2cpp.so` via Range (só leitura) | `b63661fa…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`global-metadata.dat` `1ea14cf5…` (404), `metadata_methods.jsonl`
`7d6a73ce…` (404). `libil2cpp.so` `b63661fa…` está 404 no caminho da spec
(`out/recon/il2cpp/libil2cpp.so`) mas 200 em `il2cpp_in/libil2cpp.so` (D1).

## Divergências encontradas

- **D1** — a spec diz que `libil2cpp.so` está "404 on main (not versioned;
  user PC/Drive only)". O caminho da spec está mesmo 404, mas o arquivo
  ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, HEAD 200,
  magia ELF `7f 45 4c 46` verificada). A afirmação da spec está
  desatualizada; registrada em cada veredito do lote.
- **D2** — `coroutines.jsonl` registra `callee_count: 3`, sem correspondência
  com nenhuma contagem derivada aqui (19 sites BL, 8 nomeados, 15 alvos
  distintos). Base de contagem indefinida no arquivo; não usado como
  evidência.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — janelas irmãs (ctor, Dispose, Current, Reset, factory, início):
  sem vaddr nem bytes; `metadata_methods.jsonl` ausente.
- **U2** — prova de corpo completo de MoveNext: a janela é o próximo início
  de metadados, não prova de extensão de corpo.
- **U3** — entrada/factory/ctor: função de início sozinha não certifica a
  coroutine; sem bytes de factory/ctor e sem `StartCoroutine` no `.cs`.
- **U4** — fronteira QA/jogo completa: sem observação em runtime, nada
  afirma o que acontece em parada/destruição do host.
- **U5** — callees sem resolução (`0x24a8f90` acima de todos; helpers
  `0x1b88xxx`): sem nomes sem `metadata_methods.jsonl`.
- **U6 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U7** — entrada do harness: quem chama o público `RunGeneral()` e se o
  orquestrador encadeia este filho (14 factories não nomeáveis).
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta

1. `metadata_methods.jsonl` + `global-metadata.dat` para mapear janelas
   irmãs e callees sem resolução (U1/U5) — só no PC/Drive do usuário.
2. Nomear as 14 factories do orquestrador e o chamador de `RunGeneral()`
   (U7).
3. Revisão independente deste registro antes que o filho possa ser marcado
   como done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done depende dela, e o
  aceite do pai (T026) continua bloqueado por T024/T025 e pelos demais
  blockers.
- O aceite do pai **não** está atendido por este registro como contrato de
  lifecycle: ele é só o veredito da exclusão. Qualquer leitura futura que
  trate as observações de fluxo como tabela semântica de estados contradiz
  o que está registrado aqui.
- A prova de hidden_dependency é delimitada pelos unknowns U1–U8: ela diz
  que nenhuma dependência exigida foi encontrada escondida atrás desta
  exclusão nas quatro checagens medidas, não que cada incógnita foi
  resolvida.
