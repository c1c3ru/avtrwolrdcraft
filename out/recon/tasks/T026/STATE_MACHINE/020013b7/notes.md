# Notas — T026/STATE_MACHINE/020013b7 (filho 5/5 do lote 21)

Máquina: `<MoveCameraToTheRight>d__29`, typedef 5045, token `0x020013b7`,
dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO de revisão da exclusão registrada, não um contrato
de lifecycle.** Nenhum estado, transição, efeito ou comportamento semântico
foi fabricado. Veredito: **accept_exclusion_record**,
hidden_dependency_proof **PROVEN** dentro do limite de evidência declarado
(checks a–d no `result.json`). É a menor máquina do lote — 84 bytes,
2 campos, sem parâmetros — e, com 020013b6, o quadro de callees mais limpo.

## O que foi medido (nesta rodada)

1. **Censo** — `batch-21/evidence/020013b7.json` (5.884 bytes, SHA
   `36301af515a0e73ef693f038a6395a32f986e2ee1b0afb77bcec406d8602cc0c`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28705, token `0x06007022`, rid 28706, slot 6,
   flags 481, `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, `vaddr: 0x21f8470`, `body_status:
   UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f8470..0x21f84c4`
   (84 bytes, SHA `8e168d70…`, `next_metadata_start: 0x21f84c4`, `capped:
   false`, `complete_body_proven: false`). 21 instruções alcançáveis —
   **o conjunto alcançável do censo é igual à janela inteira (84/4 = 21)**.
2. **`.bin` + desassembly independente** — `batch-21/evidence/020013b7.bin`
   (84 bytes, SHA `8e168d709e85074b617ae5230da7d1f1c7120d34d177d320016a5906a6e320ac`
   = inspection.sha256): desmontado com capstone 5.0.7. Conferência:
   **21/21 endereços, 2/2 chamadas, 3 taken edges, 1 RET** (0x21f84c0,
   nomeado separadamente, nunca contado como taken). Desassembly salvo em
   `020013b7/move-next.asm.txt`. A janela NÃO tem guarda de init de classe
   nem caminho null/throw. Fluxo observado: dispatch por estado em `+0x10`
   (estado 1 → retorno falso em 0x21f84b4; qualquer outro estado exceto 0
   → retorno falso); estado 0 chama `QAAutoPlayUtils.MoveCameraToTheRight`
   (sem argumentos), guarda o resultado em Current (`+0x18`) com write
   barrier, estado 1, retorno true; estado 1 retorna falso.
3. **Chamadas (2)** — `QAAutoPlayUtils.MoveCameraToTheRight` (alvo de
   metadados, delta `0x4000`, file_offset `0x21f44c4`) e write barrier
   `0x1b88694`. Atenção: o callee é a FUNÇÃO DE INÍCIO
   `QAAutoPlayUtils.MoveCameraToTheRight` (token `0x0600705d`,
   `method_definition_index` 28764, 0 parâmetros), não o MoveNext da
   máquina irmã `QAAutoPlayUtils::<MoveCameraToTheRight>d__4`
   (`coroutines.jsonl` vaddr `0x21fc864`, outro filho T026 sob outro dono).
   O alvo da chamada (`0x21f84c4`) é exatamente o `exclusive_stop` desta
   janela — o próximo método começa ali.
4. **`.cs` do dono** — `batch-21/evidence/QAAutoPlayLevel.cs` (SHA
   `e0654096…`, 1819 linhas). Classe `private sealed class
   <MoveCameraToTheRight>d__29 : IEnumerator<Object>, IEnumerator, IDisposable`
   (linhas 1388–1422). Campos com offsets recuperados: `<>1__state` int
   0x10 (1390), `<>2__current` object 0x18 (1391). **Só dois campos — a
   menor máquina do lote. Sem parâmetros, sem campo `<>4__this`, sem
   referência a objeto de jogo.** Os dois offsets batem com os bytes
   (estado, Current no único yield). Métodos com corpo vazio: `.ctor`
   (1406), `MoveNext()` (1408), ambos os `get_Current` (1411, 1414),
   `Reset` (1417), `Dispose` (1420). Função de início
   `MoveCameraToTheRight()` (linhas 1789–1790), **private**, sem parâmetros,
   com `[IteratorStateMachine(...)]`. **Nenhuma menção a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0).
   `QAAutoPlayLevel` é `public class` sem base (linha 3) — não é
   MonoBehaviour; quem chama o público `RunGeneral()` (linha 1804) é
   desconhecido (U7).
5. **Fila (rev 2210)** — `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies."
6. **Lista de coroutines (T032)** — `coroutines.jsonl` (SHA `cd2f04fb…`),
   linha 256: `vaddr: 0x21f8470`, `bytes: 84`, `wait_calls: []`,
   `callee_count: 1`. O valor 1 coincide aqui com o número de callees
   nomeados, mas o mesmo campo não bate com essa contagem nos irmãos
   (020013b3: 3 vs 8; 020013b4: 4 vs 2; 020013b5: 2 vs 5) — base de
   contagem indefinida, citado verbatim, não usado (D2). A linha 266 do
   mesmo arquivo é OUTRA máquina (`QAAutoPlayUtils::<MoveCameraToTheRight>d__4`,
   vaddr `0x21fc864`) — não este filho e não o callee aqui.
7. **file_offset** — re-derivado do `metadata_target` do censo DO PRÓPRIO
   filho: 1/1 em delta `0x4000`. `methods.move` file_offset `0x21f4470`;
   `calls[]` traz file_offset `0x21f44c4` para
   `QAAutoPlayUtils.MoveCameraToTheRight`.
8. **Varredura de chamadores + orquestrador** — como nos filhos 1–4: 35
   censos varridos, **nenhum nomeia `QAAutoPlayLevel.MoveCameraToTheRight`**;
   o orquestrador 020013bc chama 14 factories QA não nomeáveis (U7).

## A checagem central (a)–(d)

- **(a)** Tão limpa quanto 020013b6: o único callee não-helper é QA
  (`QAAutoPlayUtils.MoveCameraToTheRight`); a outra chamada é o write
  barrier. Nenhum callee de jogo, nenhum de UnityEngine, nenhum sem
  resolução. Nada do escopo exigido passa por esta máquina. Fecha.
- **(b)** Função de início `private` (linha 1790) em classe QA; varredura
  com 0 acertos; únicos acionamentos identificados no lote são QA→QA.
  Resta U7 (quem chama `RunGeneral()`). Fecha.
- **(c)** Campos: só estado e Current. Sem parâmetros, sem `<>4__this`,
  sem referência a objeto de jogo. Nenhum tipo/campo compartilhado com
  sistemas de jogo; só repassa o enumerador delegado. Fecha.
- **(d)** Motivo registrado bate com bytes + `.cs`: wrapper fino de
  delegação QA sem parâmetros (chamar `QAAutoPlayUtils.MoveCameraToTheRight`,
  render o resultado uma vez). Fecha.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 84 B, 21 instr., método, janela | `batch-21/evidence/020013b7.json` | `36301af5…` |
| Bytes MoveNext + desassembly (21/21, 2/2, 3 taken, 1 RET) | `batch-21/evidence/020013b7.bin` | `8e168d70…` |
| Classe/campos/métodos, linhas; início private; sem `<>4__this`; 0 StartCoroutine | `batch-21/evidence/QAAutoPlayLevel.cs` | `e0654096…` |
| vaddr/bytes; `callee_count` 1 (D2); máquina irmã `QAAutoPlayUtils::<MoveCameraToTheRight>d__4` (linha 266) | `batch-21/evidence/coroutines.jsonl` | `cd2f04fb…` |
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
2. O contrato/veredito da máquina irmã
   `QAAutoPlayUtils::<MoveCameraToTheRight>d__4` (U4) — outro filho, outro
   dono.
3. Nomear as 14 factories do orquestrador e o chamador de `RunGeneral()`
   (U7).
4. Revisão independente deste registro antes do done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null`. Este registro **ainda não passou
  por revisão independente**.
- O aceite do pai **não** está atendido como contrato de lifecycle: este
  registro é só o veredito da exclusão.
- Não confundir este filho com `QAAutoPlayUtils::<MoveCameraToTheRight>d__4`
  (outro dono, outro filho T026): o callee aqui é a função de início
  `QAAutoPlayUtils.MoveCameraToTheRight` em `0x21f84c4`, e a máquina
  delegada é coberta pelo seu próprio filho.
