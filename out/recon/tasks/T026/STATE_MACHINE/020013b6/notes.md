# Notas — T026/STATE_MACHINE/020013b6 (filho 4/5 do lote 21)

Máquina: `<MoveCamera>d__30`, typedef 5044, token `0x020013b6`, dono
`PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO de revisão da exclusão registrada, não um contrato
de lifecycle.** Nenhum estado, transição, efeito ou comportamento semântico
foi fabricado. Veredito: **accept_exclusion_record**,
hidden_dependency_proof **PROVEN** dentro do limite de evidência declarado
(checks a–d no `result.json`). É o filho com o quadro de callees mais limpo
do lote: nenhum código de jogo é alcançado.

## O que foi medido (nesta rodada)

1. **Censo** — `batch-21/evidence/020013b6.json` (6.154 bytes, SHA
   `ac6667d8885f81c33657809934ffb84f234388fa24eaa16bf1e982eb49e8333e`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28699, token `0x0600701c`, rid 28700, slot 6,
   flags 481, `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, `vaddr: 0x21f8324`, `body_status:
   UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f8324..0x21f8380`
   (92 bytes, SHA `8d19a498…`, `next_metadata_start: 0x21f8380`, `capped:
   false`, `complete_body_proven: false`). 23 instruções alcançáveis.
2. **`.bin` + desassembly independente** — `batch-21/evidence/020013b6.bin`
   (92 bytes, SHA `8d19a498fa5881c92676d57a5671c7a7e0d3a4483c67d5f78269cbea73bce8a6`
   = inspection.sha256): desmontado com capstone 5.0.7. Conferência:
   **23/23 endereços, 2/2 chamadas, 3 taken edges, 1 RET** (0x21f837c,
   nomeado separadamente, nunca contado como taken). Desassembly salvo em
   `020013b6/move-next.asm.txt`. A janela NÃO tem guarda de init de classe
   (diferente dos outros quatro filhos): só dispatch, chamada de delegação,
   store de Current e epílogo. Fluxo observado: dispatch por estado em
   `+0x10` (estado 1 → retorno falso em 0x21f8370; qualquer outro exceto 0
   → retorno falso); estado 0 passa `amount` (float, `+0x20`) e
   `onLoopAction` (`+0x28`) a `QAAutoPlayUtils.MoveCamera` e rende o
   enumerador retornado (estado 1); estado 1 retorna falso.
3. **Chamadas (2)** — `QAAutoPlayUtils.MoveCamera` (alvo de metadados,
   delta `0x4000`, file_offset `0x21f4380`) e write barrier `0x1b88694`.
   Atenção: o callee é a FUNÇÃO DE INÍCIO `QAAutoPlayUtils.MoveCamera`
   (token `0x0600705c`, `method_definition_index` 28763, 2 parâmetros),
   não o MoveNext da máquina irmã `QAAutoPlayUtils::<MoveCamera>d__3`
   (`coroutines.jsonl` vaddr `0x21fc528`, outro filho T026 sob outro dono).
   O alvo da chamada (`0x21f8380`) é exatamente o `exclusive_stop` desta
   janela — o próximo método começa ali.
4. **`.cs` do dono** — `batch-21/evidence/QAAutoPlayLevel.cs` (SHA
   `e0654096…`, 1819 linhas). Classe `private sealed class
   <MoveCamera>d__30 : IEnumerator<Object>, IEnumerator, IDisposable`
   (linhas 1349–1385). Campos com offsets recuperados: `<>1__state` int
   0x10 (1351), `<>2__current` object 0x18 (1352), `amount` float 0x20
   (1353), `onLoopAction` Action 0x28 (1354). **Os quatro offsets batem
   com os bytes** (estado, Current no único yield, amount como float s0,
   onLoopAction como x0). **Esta máquina NÃO tem campo `<>4__this`** —
   diferente dos outros quatro filhos; carrega só seus parâmetros.
   Métodos com corpo vazio: `.ctor` (1369), `MoveNext()` (1371), ambos os
   `get_Current` (1374, 1377), `Reset` (1380), `Dispose` (1383). Função de
   início `MoveCamera(float amount, Action onLoopAction = null)` (linhas
   1786–1787), **private**, com `[IteratorStateMachine(...)]`. **Nenhuma
   menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0).
   `QAAutoPlayLevel` é `public class` sem base (linha 3) — não é
   MonoBehaviour; quem chama o público `RunGeneral()` (linha 1804) é
   desconhecido (U7).
5. **Fila (rev 2210)** — `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies."
6. **Lista de coroutines (T032)** — `coroutines.jsonl` (SHA `cd2f04fb…`),
   linha 255: `vaddr: 0x21f8324`, `bytes: 92`, `wait_calls: []`,
   `callee_count: 1`. O valor 1 coincide aqui com o número de callees
   nomeados, mas o mesmo campo não bate com essa contagem nos irmãos
   (020013b3: 3 vs 8; 020013b4: 4 vs 2; 020013b5: 2 vs 5) — base de
   contagem indefinida, citado verbatim, não usado (D2). A linha 265 do
   mesmo arquivo é OUTRA máquina (`QAAutoPlayUtils::<MoveCamera>d__3`,
   vaddr `0x21fc528`) — não este filho e não o callee aqui.
7. **file_offset** — re-derivado do `metadata_target` do censo DO PRÓPRIO
   filho: 1/1 em delta `0x4000`. `methods.move` file_offset `0x21f4324`;
   `calls[]` traz file_offset `0x21f4380` para `QAAutoPlayUtils.MoveCamera`.
8. **Varredura de chamadores + orquestrador** — como nos filhos 1–3: 35
   censos varridos, **nenhum nomeia `QAAutoPlayLevel.MoveCamera`** (a
   chamada a `QAAutoPlayUtils.MoveCamera` no próprio censo tem
   `declaring_type` diferente e é excluída pelo filtro); o orquestrador
   020013bc chama 14 factories QA não nomeáveis (U7).

## A checagem central (a)–(d)

- **(a)** A mais limpa do lote: o único callee não-helper é QA
  (`QAAutoPlayUtils.MoveCamera`); a outra chamada é o write barrier.
  Nenhum callee de jogo, nenhum de UnityEngine, nenhum sem resolução.
  Nada do escopo exigido passa por esta máquina. Fecha.
- **(b)** Função de início `private` (linha 1787) em classe QA; varredura
  com 0 acertos; únicos acionamentos identificados no lote são QA→QA.
  Resta U7 (quem chama `RunGeneral()`). Fecha.
- **(c)** Campos: só locais da máquina (estado, Current, amount,
  onLoopAction). Sem `<>4__this`, sem referência a objeto de jogo.
  Nenhum tipo/campo compartilhado com sistemas de jogo; só repassa
  parâmetros a um helper QA. Fecha.
- **(d)** Motivo registrado bate com bytes + `.cs`: wrapper fino de
  delegação QA (passar amount/onLoopAction a `QAAutoPlayUtils.MoveCamera`,
  render o resultado uma vez). Fecha.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 92 B, 23 instr., método, janela | `batch-21/evidence/020013b6.json` | `ac6667d8…` |
| Bytes MoveNext + desassembly (23/23, 2/2, 3 taken, 1 RET) | `batch-21/evidence/020013b6.bin` | `8d19a498…` |
| Classe/campos/métodos, linhas; início private; sem `<>4__this`; 0 StartCoroutine | `batch-21/evidence/QAAutoPlayLevel.cs` | `e0654096…` |
| vaddr/bytes; `callee_count` 1 (D2); máquina irmã `QAAutoPlayUtils::<MoveCamera>d__3` (linha 265) | `batch-21/evidence/coroutines.jsonl` | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | `fd47d6cd…` |
| Varredura: 0 acertos p/ este filho | `batch-21/evidence/callers-sweep/*.json` (35 arquivos) | — |
| Orquestrador: 14 factories QA + StartCoroutine | `batch-21/evidence/020013bc.bin` / `.json` | `3e154a8c…` / `56f7b761…` |

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (404 no caminho da spec,
  mas presente em `il2cpp_in/libil2cpp.so`; ver filho 1).
- **D2** — `callee_count: 1` coincide aqui com callees nomeados, mas o
  campo não tem base de contagem definida (não bate nos irmãos). Não usado
  como evidência.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — janelas irmãs (ctor, Dispose, Current, Reset, factory, início).
- **U2** — prova de corpo completo de MoveNext.
- **U3** — entrada/factory/ctor; função de início sozinha não certifica.
- **U4** — fronteira QA/jogo: o que o enumerador delegado faz (máquina
  irmã sob outro dono, fora deste registro) + parada/destruição do host.
- **U5** — só o write barrier `0x1b88694` (a única outra chamada tem alvo).
- **U6 — dependências T022/T023/T024/T025**: não examinadas; T024/T025 são
  blockers do aceite do pai.
- **U7** — entrada do harness (`RunGeneral()`; 14 factories do orquestrador).
- **U8** — cobertura global (1 de 449 máquinas).

## O que falta

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404) para
   mapear janelas irmãs (U1).
2. O contrato/veredito da máquina irmã `QAAutoPlayUtils::<MoveCamera>d__3`
   (U4) — outro filho, outro dono.
3. Nomear as 14 factories do orquestrador e o chamador de `RunGeneral()`
   (U7).
4. Revisão independente deste registro antes do done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null`. Este registro **ainda não passou
  por revisão independente**.
- O aceite do pai **não** está atendido como contrato de lifecycle: este
  registro é só o veredito da exclusão.
- Não confundir este filho com `QAAutoPlayUtils::<MoveCamera>d__3`
  (outro dono, outro filho T026): o callee aqui é a função de início
  `QAAutoPlayUtils.MoveCamera` em `0x21f8380`, e a máquina delegada é
  coberta pelo seu próprio filho.
