# Notas — T026/STATE_MACHINE/020013b5 (filho 3/5 do lote 21)

Máquina: `<FocusOnClickOn>d__21`, typedef 5043, token `0x020013b5`, dono
`PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO de revisão da exclusão registrada, não um contrato
de lifecycle.** Nenhum estado, transição, efeito ou comportamento semântico
foi fabricado. Veredito: **accept_exclusion_record**,
hidden_dependency_proof **PROVEN** dentro do limite de evidência declarado
(checks a–d no `result.json`). **É o filho com a evidência de acionamento
mais forte do lote: o chamador está identificado** — o iterador QA 0200139e
`<ClickOnLevelChanger>d__20` chama a factory desta máquina duas vezes.

## O que foi medido (nesta rodada)

1. **Censo** — `batch-21/evidence/020013b5.json` (18.974 bytes, SHA
   `4d04ba0fcb54d62e18c1418800debdfb8260657fdf4db677ab24f5dd9a8b5340`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28693, token `0x06007016`, rid 28694, slot 6,
   flags 481, `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, `vaddr: 0x21f816c`, `body_status:
   UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f816c..0x21f82b0`
   (324 bytes, SHA `41faa16b…`, `next_metadata_start: 0x21f82b0`, `capped:
   false`, `complete_body_proven: false`). 81 instruções alcançáveis.
2. **`.bin` + desassembly independente** — `batch-21/evidence/020013b5.bin`
   (324 bytes, SHA `41faa16b09814e16a4da3294c2e4eb99198ca50cb54e08ac44034224191902cf`
   = inspection.sha256): desmontado com capstone 5.0.7. Conferência:
   **81/81 endereços, 10/10 chamadas, 11 taken edges, 1 RET** (0x21f82a8,
   nomeado separadamente, nunca contado como taken). Desassembly salvo em
   `020013b5/move-next.asm.txt`. Fluxo observado: guarda de init de classe
   (duas); dispatch por estado em `+0x10` (estado 2 → retorno falso em
   0x21f825c; estado 1 → bloco Click em 0x21f8264; qualquer outro exceto 0 →
   retorno falso); estado 0 lê `gameObject.transform.position`, chama
   `CameraMovementClampper.TweenToXPosition` e rende `WaitForSeconds` 0.3f
   (estado 1); estado 1 chama `QAAutoPlayLevel.Click(gameObject)` e rende o
   enumerador (estado 2); estado 2 retorna falso.
3. **Chamadas (10)** — 5 com alvo de metadados (delta `0x4000` em 5/5):
   `GameObject.get_transform`, `Transform.get_position`,
   `PWC.CameraMovementClampper.TweenToXPosition` (namespace PWC, fora de
   QA; também em `wait_calls` no `coroutines.jsonl`),
   `WaitForSeconds..ctor`, `QAAutoPlayLevel.Click`. Sem alvo: 2× init helper
   `0x1b886e8`, write barrier `0x1b88694`, alloc `0x1b88970`, throw helper
   `0x1b88980`. **Todas as chamadas não-helper têm alvo de metadados** —
   este é o filho mais bem resolvido do lote nesse aspecto.
4. **`.cs` do dono** — `batch-21/evidence/QAAutoPlayLevel.cs` (SHA
   `e0654096…`, 1819 linhas). Classe `private sealed class
   <FocusOnClickOn>d__21 : IEnumerator<Object>, IEnumerator, IDisposable`
   (linhas 1310–1347). Campos com offsets recuperados: `<>1__state` int
   0x10 (1312), `<>2__current` object 0x18 (1313), `gameObject` GameObject
   0x20 (1314), `<>4__this` QAAutoPlayLevel 0x28 (1315). **Os quatro
   offsets batem com os bytes** (estado, Current nos dois yields,
   gameObject, this). Métodos com corpo vazio: `.ctor` (1330),
   `MoveNext()` (1332), ambos os `get_Current` (1335, 1338), `Reset`
   (1341), `Dispose` (1344). Função de início `FocusOnClickOn(GameObject
   gameObject)` (linhas 1759–1760), **private**, com
   `[IteratorStateMachine(...)]`. **Nenhuma menção a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0).
   `QAAutoPlayLevel` é `public class` sem base (linha 3) — não é
   MonoBehaviour; quem chama o público `RunGeneral()` (linha 1804) é
   desconhecido (U7).
5. **Fila (rev 2210)** — `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies."
6. **Lista de coroutines (T032)** — `coroutines.jsonl` (SHA `cd2f04fb…`),
   linha 254: `vaddr: 0x21f816c`, `bytes: 324`, `wait_calls:
   ["CameraMovementClampper.TweenToXPosition"]`, `callee_count: 2`. O
   `wait_calls` bate com a chamada em 0x21f8224. O `callee_count` 2 não
   bate com nenhuma contagem derivada aqui (10 sites BL, 5 nomeados, 10
   alvos distintos); base de contagem indefinida — citado verbatim, não
   usado (D2).
7. **file_offset** — re-derivado dos `metadata_targets` do censo DO PRÓPRIO
   filho: 5/5 em delta `0x4000`. `methods.move` file_offset `0x21f416c`;
   cada `calls[]` com alvo traz seu file_offset. **Factory conhecida**:
   `FocusOnClickOn` vaddr `0x21ef76c`, file_offset `0x21eb76c`, token
   `0x06006f13`, `method_definition_index` 28434 — do alvo de metadados
   do censo irmão 0200139e (ver item 8), não do censo deste filho. O corpo
   da factory NÃO foi baixado nem desmontado nesta rodada (U1/U3).
8. **Chamador identificado (varredura de 35 censos)** — os censos dos 35
   filhos T026 de `QAAutoPlayLevel` foram baixados e pesquisados. Os
   únicos acertos da varredura inteira são para ESTE filho: 0200139e
   `<ClickOnLevelChanger>d__20` chama `FocusOnClickOn` (factory
   `0x21ef76c`) duas vezes, sites 0x21f28cc e 0x21f2958. O chamador é um
   iterador QA (filho T026, também excluído). Ressalva: o censo só lista
   chamadas do seu conjunto alcançável, e métodos não-iteradores não têm
   censo; o que fecha a questão do acionamento por jogo é o modificador
   `private` (check b), não a varredura sozinha.
9. **Orquestrador `RunGeneralCoroutine` (020013bc)** — desassembly
   independente da janela inteira (1760 bytes, 440 instruções): 14 alvos
   BL na região QA + `StartCoroutine` em 0x21f9794. **A factory deste
   filho (`0x21ef76c`) NÃO está entre os 14** — o orquestrador não
   encadeia esta máquina. As outras 13 factories não são nomeáveis sem
   `metadata_methods.jsonl` (U7).
10. **Floats `.rodata`** — resolvidos por Range no `.so` in-repo:
    `0xb30054` = 0.2f (passado ao `TweenToXPosition`) e `0xb30110` = 0.3f
    (duração do `WaitForSeconds`).

## A checagem central (a)–(d)

- **(a)** Resolvidos: Unity (`get_transform`, `get_position`,
  `WaitForSeconds..ctor`), um método de jogo
  (`CameraMovementClampper.TweenToXPosition`) e um método QA (`Click`).
  O callee de jogo é dependência DESTA máquina (QA→jogo): excluir o
  chamador não esconde o chamado. Fecha.
- **(b)** A mais forte do lote: função de início `private` (linha 1760);
  chamador identificado e é QA (0200139e, 2 sites); orquestrador NÃO
  chama esta factory. Resta U7 (quem chama `RunGeneral()`). Fecha.
- **(c)** Campos: estado, Current, `gameObject` (alvo do clique) e dono
  QA. A máquina lê um objeto de jogo e aciona câmera + clique sobre ele;
  não possui estado mutável compartilhado de jogo; o jogo não depende
  dela. Fecha.
- **(d)** Motivo registrado bate com bytes + `.cs`: automação de QA de
  foco-e-clique (mover câmera X até o objeto, esperar 0.3s, clicar).
  Fecha.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 324 B, 81 instr., método, janela | `batch-21/evidence/020013b5.json` | `4d04ba0f…` |
| Bytes MoveNext + desassembly (81/81, 10/10, 11 taken, 1 RET) | `batch-21/evidence/020013b5.bin` | `41faa16b…` |
| Classe/campos/métodos, linhas; início private; 0 StartCoroutine | `batch-21/evidence/QAAutoPlayLevel.cs` | `e0654096…` |
| vaddr/bytes; `wait_calls` com TweenToXPosition; `callee_count` 2 (D2) | `batch-21/evidence/coroutines.jsonl` (linha 254) | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | `fd47d6cd…` |
| Chamador: 0200139e, 2 sites, factory 0x21ef76c | `batch-21/evidence/callers-sweep/0200139e.json` | — |
| Orquestrador: factory 0x21ef76c ausente dos 14 alvos | `batch-21/evidence/020013bc.bin` / `.json` | `3e154a8c…` / `56f7b761…` |
| Floats 0.2f / 0.3f | `il2cpp_in/libil2cpp.so` via Range (só leitura) | `b63661fa…` |

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (404 no caminho da spec,
  mas presente em `il2cpp_in/libil2cpp.so`; ver filho 1).
- **D2** — `callee_count: 2` sem correspondência com contagens derivadas
  (10 sites, 5 nomeados, 10 alvos distintos). Não usado como evidência.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — janelas irmãs (ctor, Dispose, Current, Reset, início) + corpo da
  factory (vaddr conhecido, corpo não medido).
- **U2** — prova de corpo completo de MoveNext.
- **U3** — entrada/factory/ctor; função de início sozinha não certifica
  (o acionador é conhecido — 0200139e — mas o corpo da factory não).
- **U4** — fronteira QA/jogo completa (sem observação em runtime).
- **U5** — só os helpers `0x1b88xxx` (todas as chamadas não-helper têm
  alvo de metadados neste filho).
- **U6 — dependências T022/T023/T024/T025**: não examinadas; T024/T025 são
  blockers do aceite do pai.
- **U7** — entrada do harness (`RunGeneral()`); o acionador desta máquina
  já é conhecido, então U7 aqui é só o ponto de entrada acima dele.
- **U8** — cobertura global (1 de 449 máquinas).

## O que falta

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404) para
   mapear janelas irmãs (U1).
2. Desassembly da factory em `0x21ef76c` e das janelas irmãs (U1/U3) —
   só necessário se a máquina voltar ao escopo exigido; não para o
   veredito.
3. O chamador de `RunGeneral()` (U7).
4. Revisão independente deste registro antes do done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null`. Este registro **ainda não passou
  por revisão independente**.
- O aceite do pai **não** está atendido como contrato de lifecycle: este
  registro é só o veredito da exclusão.
- Este é o filho com a checagem (b) mais forte do lote (acionador
  identificado, QA, 2 sites; orquestrador verificado como não-chamador).
  Mesmo assim, a prova é delimitada pelos unknowns U1–U8.
