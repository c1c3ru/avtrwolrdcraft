# Notas — T026/STATE_MACHINE/020013b4 (filho 2/5 do lote 21)

Máquina: `<EnsurePhoneContactsPageOpen>d__11`, typedef 5042, token
`0x020013b4`, dono `PWC.QA.Autoplay.QAAutoPlayLevel`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila,
nenhum clone, nenhum script do repo executado.

**Este filho é um VEREDITO de revisão da exclusão registrada, não um contrato
de lifecycle.** Nenhum estado, transição, efeito ou comportamento semântico
foi fabricado. Veredito: **accept_exclusion_record**,
hidden_dependency_proof **PROVEN** dentro do limite de evidência declarado
(checks a–d no `result.json`).

## O achado principal: o censo deste filho é truncado (D1)

O censo registra só **37 instruções alcançáveis** de uma janela de 736 bytes
(184 instruções). O extrator de grafo parou no branch indireto `br x10`
(0x21f7e98, aresta de tipo `BR` no censo) e nunca viu o resto do corpo: só
5 chamadas (todas init helpers) e 2 taken edges. O desassembly independente
da janela inteira, feito nesta rodada com capstone 5.0.7, encontra **184
instruções, 31 chamadas BL e 20 taken edges** — os 37 endereços, as 5
chamadas e os 2 taken edges do censo foram todos confirmados (37/37, 5/5,
2/2), e 26 chamadas e 18 taken edges adicionais estavam na região que o
censo não alcançou. O veredito se baseia na janela inteira desmontada aqui,
não no censo truncado. Desassembly salvo em `020013b4/move-next.asm.txt`.

## O que foi medido (nesta rodada)

1. **Censo** — `batch-21/evidence/020013b4.json` (8.588 bytes, SHA
   `d3da48b2d6a95be4b5564cae49aa56401ed7677d47331991c6553d1bad5ad706`,
   re-verificado contra a spec): status `bounded_flow_only`,
   `semantic_completion: false`, `can_accept_machine: false`,
   `scope_disposition: excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28687, token `0x06007010`, rid 28688, slot 6,
   flags 481, `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, `vaddr: 0x21f7e18`, `body_status:
   UNKNOWN_not_recovered_by_inventory`. Janela de inspeção: `0x21f7e18..0x21f80f8`
   (736 bytes, SHA `29009da9…`, `next_metadata_start: 0x21f80f8`, `capped:
   false`, `complete_body_proven: false`). **0 `metadata_targets`** no censo
   — por isso o file_offset deste filho usa o delta do lote, sinalizado
   explicitamente (item 7).
2. **`.bin` + desassembly independente (janela inteira)** —
   `batch-21/evidence/020013b4.bin` (736 bytes, SHA
   `29009da956e284bf280b4d6698326d54f3e707c09138d2de3b6816aa802bb31f` =
   inspection.sha256). Fluxo observado: guarda de init de classe; dispatch
   por estado em `+0x10` com `cmp #6` + `b.hi` para retorno falso e **jump
   table** via `br x10`; estados 0 e 1 fazem lookups genéricos e rendem
   enumeradores de factories QA; estado 2 busca o `ContactsContent`,
   verifica nulo/igualdade e compara floats com 0.3f/0.6f; estados 3 e 5
   chamam métodos sobre o `ContactsContent` e esperam 0.5s; estados 4 e 6
   retornam falso imediatamente (ver item 3). Seis yields, todos com
   `Current (+0x18)` + write barrier + retorno verdadeiro: dois enumeradores
   (0x21ef180 → estado 1; 0x21ef1f4 → estado 2) e quatro `WaitForSeconds`
   0.5f (estado 2→3, 2→5, 3→4, 5→6).
3. **Jump table resolvida a partir do `.so` in-repo (só leitura)** — a
   tabela está em `0xb565ff` (segmento LOAD#1, file offset `0xb565ff`,
   buscado por Range com offsets calculados por programa a partir dos
   headers ELF — nunca à mão). Bytes `[4, 23, 41, 86, 0, 106, 0]`; base
   `0x21f7e9c`, alvo = base + byte×4: estado 0→0x21f7eac, 1→0x21f7ef8,
   2→0x21f7f40, 3→0x21f7ff4, 4→0x21f7e9c (retorno falso), 5→0x21f8044,
   6→0x21f7e9c (retorno falso). Floats `.rodata` usados: `0xb30110` =
   0.3f e `0xb2fdc4` = 0.6f. O build do `.so` foi verificado contra o
   `.bin` do censo (16 bytes no file offset `0x21f3ad8` idênticos aos do
   `.bin` de 020013b3 — ver o veredito do filho 1).
4. **Chamadas (31)** — 5 do censo (init helpers) + 26 da região não
   alcançada. Nomeadas por identificação cruzada com alvos de metadados
   de censos irmãos (mesmo endereço): `Object.op_Equality` (0x3ccb8d8) e
   `WaitForSeconds..ctor` (0x3cd11cc, 4×, 0.5f). Na região QA
   (`0x21efxxx`): 0x21ef180 e 0x21ef1f4, factories/helpers que retornam
   enumeradores rendidos. Sem resolução: 0x25cb678 (2×, formato de lookup
   genérico), 0x25cb0d0 (resultado guardado em `contactsContent +0x28`),
   0x21122fc e 0x2112304 (chamados com `x0 = contactsContent`), 0x3cc60b0
   (região UnityEngine, `x0 = xzr`), mais helpers `0x1b88xxx` (init,
   write barrier, alloc, throw). 0x25cb0d0 aparece também nos censos
   0200139e/020013a2 sem alvo de metadados.
5. **`.cs` do dono** — `batch-21/evidence/QAAutoPlayLevel.cs` (SHA
   `e0654096…`, 1819 linhas). Classe `private sealed class
   <EnsurePhoneContactsPageOpen>d__11 : IEnumerator<Object>, IEnumerator,
   IDisposable` (linhas 1271–1307). Campos com offsets recuperados:
   `<>1__state` int 0x10 (1273), `<>2__current` object 0x18 (1274),
   `<>4__this` QAAutoPlayLevel 0x20 (1275), `<contactsContent>5__2`
   ContactsContent 0x28 (1276). **Os quatro offsets batem com os bytes**
   (estado, Current nos seis yields, this, contactsContent). Métodos com
   corpo vazio: `.ctor` (1291), `MoveNext()` (1293), ambos os `get_Current`
   (1296, 1299), `Reset` (1302), `Dispose` (1305). Função de início
   `EnsurePhoneContactsPageOpen()` (linhas 1752–1753), **private**, sem
   parâmetros, com `[IteratorStateMachine(...)]`. **Nenhuma menção a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0).
   `QAAutoPlayLevel` é `public class` sem base (linha 3) — não é
   MonoBehaviour; quem chama o público `RunGeneral()` (linha 1804) é
   desconhecido (U7).
6. **Fila (rev 2210)** — `batch-20-24/tasks_main.json` (SHA `c1c36dfa…`):
   estado `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies."
7. **file_offset — DELTA DO LOTE, sinalizado explicitamente** — o censo
   deste filho tem **0 `metadata_targets`**, então nenhum delta pode ser
   re-derivado dos alvos dele. `methods.move` file_offset `0x21f3e18` =
   `0x21f7e18 − 0x4000`, usando o delta do lote provado nos irmãos
   (020013b3 8/8, 020013b5 5/5, 020013b6 1/1, 020013b7 1/1 alvos em
   `0x4000`) e nos program headers ELF de `il2cpp_in/libil2cpp.so`. Os
   dois `calls[]` nomeados por identificação cruzada trazem file_offset
   pelo mesmo delta (`op_Equality` 0x3cc78d8, `WaitForSeconds..ctor`
   0x3ccd1cc — os mesmos valores dos alvos próprios de 020013b3/020013b5).
8. **Lista de coroutines (T032)** — `coroutines.jsonl` (SHA `cd2f04fb…`),
   linha 253: `vaddr: 0x21f7e18`, `bytes: 736`, `wait_calls: []`,
   `callee_count: 4`. O `callee_count` 4 não bate com nenhuma contagem
   derivada aqui (31 sites BL, 14 alvos distintos, 2 nomeados); base de
   contagem indefinida — citado verbatim, não usado (D3).
9. **Varredura de chamadores + orquestrador** — como no filho 1: 35 censos
   varridos, **nenhum nomeia `EnsurePhoneContactsPageOpen`**; o
   orquestrador 020013bc chama 14 factories QA não nomeáveis (U7).

## A checagem central (a)–(d)

- **(a)** Resolvidos: só Unity (`op_Equality`, `WaitForSeconds..ctor`) +
  duas factories QA que rendem enumeradores. Cinco callees sem nome
  (U5), dois deles recebendo o objeto de jogo `ContactsContent` — ou seja,
  alcançam métodos de tipo de jogo na direção QA→jogo. Todos são callees
  DESTA máquina excluída: excluir o chamador não esconde o chamado. Fecha.
- **(b)** Função de início `private` (linha 1753) em classe QA; varredura
  com 0 acertos; únicos acionamentos identificados no lote são QA→QA.
  Resta U7 (quem chama `RunGeneral()`). Fecha.
- **(c)** Campos: estado, Current, dono QA e `contactsContent` (tipo de UI
  de jogo). A máquina lê/aciona a UI de contatos do telefone e espera;
  não possui estado mutável compartilhado de jogo; o jogo não depende
  dela. Fecha.
- **(d)** Motivo registrado bate com bytes + `.cs`: automação de QA de
  contatos do telefone (buscar o conteúdo, verificar, esperas de 0.5s,
  limiares 0.3f/0.6f). Fecha.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo truncado: 37 instr., 5 chamadas, 2 taken, 1 BR | `batch-21/evidence/020013b4.json` | `d3da48b2…` |
| Janela inteira: 184 instr., 31 chamadas, 20 taken, 1 RET | `batch-21/evidence/020013b4.bin` | `29009da9…` |
| Jump table `[4,23,41,86,0,106,0]`; floats 0.3f/0.6f | `il2cpp_in/libil2cpp.so` via Range (só leitura) | `b63661fa…` |
| Classe/campos/métodos, linhas; início private; 0 StartCoroutine | `batch-21/evidence/QAAutoPlayLevel.cs` | `e0654096…` |
| vaddr/bytes; `callee_count` 4 (D3) | `batch-21/evidence/coroutines.jsonl` (linha 253) | `cd2f04fb…` |
| Estado pending, deps, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `batch-20-24/specs_batch-21.json` | `fd47d6cd…` |
| Varredura: 0 acertos p/ este filho | `batch-21/evidence/callers-sweep/*.json` (35 arquivos) | — |
| Orquestrador: 14 factories QA + StartCoroutine | `batch-21/evidence/020013bc.bin` / `.json` | `3e154a8c…` / `56f7b761…` |

## Divergências encontradas

- **D1** — censo truncado em 37/184 instruções (parou no `br x10`).
  A janela inteira foi desmontada aqui; os números do censo foram
  confirmados no que ele alcançou, não tomados como corpo total.
- **D2** — spec desatualizada sobre `libil2cpp.so` (404 no caminho da spec,
  mas presente em `il2cpp_in/libil2cpp.so`; ver filho 1).
- **D3** — `callee_count: 4` sem correspondência com contagens derivadas
  (31 sites, 14 alvos distintos, 2 nomeados). Não usado como evidência.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — janelas irmãs (ctor, Dispose, Current, Reset, factory, início).
- **U2** — prova de corpo completo (janela = próximo início de metadados;
  a jump table está resolvida, mas a extensão do corpo não está provada).
- **U3** — entrada/factory/ctor; função de início sozinha não certifica.
- **U4** — fronteira QA/jogo completa (sem observação em runtime).
- **U5** — callees sem resolução: 0x25cb678, 0x25cb0d0, 0x21122fc,
  0x2112304, 0x3cc60b0, 0x21ef180, 0x21ef1f4 + helpers `0x1b88xxx`.
- **U6 — dependências T022/T023/T024/T025**: não examinadas; T024/T025 são
  blockers do aceite do pai.
- **U7** — entrada do harness (`RunGeneral()`; 14 factories do orquestrador).
- **U8** — cobertura global (1 de 449 máquinas).

## O que falta

1. `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404) para
   mapear janelas irmãs e callees sem resolução (U1/U5).
2. Nomear as 14 factories do orquestrador e o chamador de `RunGeneral()`
   (U7).
3. Revisão independente deste registro antes do done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null`. Este registro **ainda não passou
  por revisão independente**.
- O aceite do pai **não** está atendido como contrato de lifecycle: este
  registro é só o veredito da exclusão.
- Atenção do revisor: o censo deste filho é truncado (D1). Quem reler só o
  censo verá 5 chamadas; a janela inteira tem 31. Os números do veredito
  vêm do desassembly independente (`move-next.asm.txt`), com o censo
  confirmado apenas no que ele alcançou.
