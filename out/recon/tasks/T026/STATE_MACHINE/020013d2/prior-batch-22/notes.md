# Notas — T026/STATE_MACHINE/020013d2 (filho 3/5 do lote 22)

Máquina: `<RunCoroutine>d__5`, typedef 5072, token `0x020013d2`,
dono `PWC.QA.Autoplay.QAAutoPlayWorld`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: partial — e este é o filho mais forte do lote para partial.**
O censo cobre só 102 das 513 instruções e 23 dos 89 call sites, porque não
seguiu a jump table; a jump table FOI resolvida nesta rodada a partir do
`libil2cpp.so` (9/9 alvos verificados) e os corpos de estado chamam 29 alvos
distintos sem nome, incluindo um dispatch virtual, enquanto os campos da
máquina guardam objetos do mundo do jogo (`WorldBuilding`,
`WorldBuildingLevel`). A prova de que a exclusão não esconde dependência
exigida NÃO fecha. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `evidence/020013d2.json` (22.334 bytes, SHA
   `00c43a01461c8a449da805212249725483dddf716ce012f0db900a0af502d28b`,
   baixado da main e re-verificado contra a spec): status
   `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28853, token `0x060070b6`, rid 28854, slot 6,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21fce30`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção
   `0x21fce30–0x21fd634`, 2052 bytes, `capped: false`,
   `complete_body_proven: false`, `next_metadata_start: 0x21fd634`,
   `.bin` em `out/recon/t026-flow-census/020013d2.bin`. O "bytes: 2052" da
   spec é a contagem de bytes da inspeção, não o tamanho do JSON (22.334).
   **Todos os `calls` do censo têm `metadata_targets: []`** — 23 sites, todos
   BL para `0x1b886e8` no prólogo de init.
2. **Bin + desassembly independente** — `evidence/020013d2.bin` (2052 bytes,
   SHA `536fb8b7db8456ed50b96c5922a7ffd8f6d25f5db0002048a593040da7d70997`,
   re-verificado contra `inspection.sha256`), desmontado com capstone 5.0.7.
   Decodificação linear completa: **513 instruções, sem lacunas** (todos os
   endereços de 4 em 4 bytes entre `0x21fce30` e `0x21fd634` decodificam).
   O conjunto alcançável do censo (102 instruções) é um subconjunto estrito,
   em 3 trechos: prólogo+dispatch `0x21fce30–0x21fcf9c`, retorno false
   `0x21fd4f0–0x21fd4f4`, epílogo `0x21fd60c–0x21fd628`. O censo não seguiu o
   BR indireto em `0x21fcf9c` (edge kind `BR`, target null), então nenhum
   dos 9 corpos de estado está no seu conjunto alcançável.
   - Taken do censo (3): `0x21fce58`, `0x21fcf80`, `0x21fd4f4`. RET do censo:
     `0x21fd628` (1, separado). Na janela completa: 53 branches da família b
     strict, 1 RET em `0x21fd628`, 1 BR em `0x21fcf9c`, 1 BLR em `0x21fd5cc`.
   - Call sites na janela completa: **89 (88 BL + 1 BLR), 30 alvos
     distintos** (29 BL + registrador x8). O censo lista só 23 — os 66
     restantes (65 BL + 1 BLR) estão nos corpos de estado.
3. **Jump table RESOLVIDA a partir do `libil2cpp.so` (só leitura)** —
   o dispatch em `0x21fcf84–0x21fcf9c` lê `<>1__state`, compara com 8
   (`b.hi` → retorno false) e indexa uma tabela de u16:
   `adrp x9` + `add #0x630`, `adr x10, #0x21fcfa0`,
   `ldrh w11, [x9, x8, lsl #1]`, `add x10, x10, x11, lsl #2`, `br x10`.
   Correção de leitura feita nesta rodada: o capstone imprime o `adrp` com
   o endereço absoluto da página-alvo, não com o offset — a primeira
   tentativa usou o offset como endereço e buscou bytes errados (código,
   não tabela). A decodificação manual dos bytes da instrução (raw
   `0xd0ff4ac9` em `0x21fcf88`) dá página-alvo `0xb56000`; tabela em vaddr
   `0xb56630`, file offset `0xb56630` (primeiro segmento LOAD, delta `0x0`,
   confirmado pelos program headers em `evidence/elf_hdr.bin`, 4096 bytes,
   SHA `1a4d897c8f5407518af92dfebda32dfde64bc0449e330e2a20abb0d896463061`).
   `evidence/jt.bin` (32 bytes, SHA
   `05438fd300d1d4122522ffd9c63f90c79672bb1d375c2c7c46589362c137abf5`):
   entradas u16, alvo = `0x21fcfa0` + entrada×4. **9/9 alvos verificados
   como inícios reais de instrução** na decodificação linear: estado 0 →
   `0x21fcfa0`, 1 → `0x21fcfc4`, 2 → `0x21fd064`, 3 → `0x21fd2a4`, 4 →
   `0x21fd2d8`, 5 → `0x21fd330`, 6 → `0x21fd3b8`, 7 → `0x21fd318`, 8 →
   `0x21fd3fc`.
   - Fluxo medido (só o observável): entrada salva registradores e faz 23
     BL `0x1b886e8` com ponteiros de classe (prólogo de init). Dispatch por
     jump table sobre o estado (0–8). Estado 0 é o bloco de yield-true.
     Estado 1 inicializa o estado em -1, carrega o dono `<>4__this`
     (offset `0x20`) e sua lista de prédios, e entra no loop de prédios.
     Estados 2–8 iteram prédios e níveis: carregam entradas
     `WorldBuilding` e arrays `WorldBuildingLevel[]` (campos em offsets
     `0x28`, `0x30`, `0x38`, `0x40`), chamam alvos em `0x2xxxxxx`/`0x3xxxxxx`,
     constroem esperas com constantes float 0.5, 1.0 e 5.0, e fazem yield.
     Um dispatch virtual ocorre em `0x21fd5cc` (`ldp x8, x2, [x0]`;
     `blr x8`) após varredura de slot de vtable. O caminho de
     nulo/erro converge em BL `0x1b88980` (`0x21fd62c`) e BL `0x1b88988`
     (`0x21fd630`). Retorno false: `mov w0, wzr` em `0x21fd4f0`;
     retorno true: `mov w0, #1` em `0x21fd608`; ambos chegam ao epílogo e
     ao RET em `0x21fd628`.
   - Único callee nomeável por casamento de endereço com um censo com
     metadados de um irmão: `0x3ccb8d8` = `UnityEngine.Object.op_Equality`
     (fixado no censo do filho 020013ce). Nenhum outro nome de callee é
     afirmado: não há `metadata_targets` para este filho.
4. **file_offset** — o censo deste filho tem ZERO `metadata_targets`, então
   o delta não pode ser re-derivado dos seus próprios alvos. Julgado pelo
   delta do lote `0x4000`: provado pelos irmãos 020013cd/020013ce a partir
   dos próprios alvos deles, pelo delta do segmento RX do ELF (vaddr menos
   file offset `0x4000`, lido dos program headers nesta rodada) e
   **verificado diretamente para este filho**: `evidence/so_probe.bin`
   (16 bytes, SHA `b65db1895bc57ccf794112e7cf7893a2eeafb70e20b62772be0254411092fb27`)
   — bytes do `.so` no file offset `0x21f8e30` (vaddr `0x21fce30` menos
   `0x4000`) — **batem exatamente com o início do `.bin` do censo**.
   MoveNext: vaddr `0x21fce30` → file_offset `0x21f8e30`. Os file_offsets
   dos 29 alvos BL sem nome são derivados aplicando o delta e estão
   sinalizados como tal no `result.json` (não são pinned por metadados).
5. **.cs do dono — EXISTE e foi lido** — `evidence/QAAutoPlayWorld.cs`
   (1.954 bytes, SHA `d41c9e10faddb645b08eaf78d999447084bac0fbd940931eb8619d08eb1613a1`,
   idêntico ao SHA baixado no filho 020013cd). Classe
   `private sealed class <RunCoroutine>d__5 : IEnumerator<Object>,
   IEnumerator, IDisposable` (linhas 17–50). Campos com offsets recuperados,
   que batem com os offsets lidos pelo desassembly: `<>1__state` int `0x10`,
   `<>2__current` object `0x18`, `<>4__this` QAAutoPlayWorld `0x20`,
   `<buildings>5__2` List<WorldBuilding> `0x28`, `<building>5__3`
   WorldBuilding `0x30`, `<>7__wrap3` WorldBuildingLevel[] `0x38`,
   `<>7__wrap4` int `0x40`. Métodos de corpo vazio no Cpp2IL: `MoveNext()`
   (linha 40), `.ctor` (37), `Dispose` (48), `Reset` (46), ambos os
   `get_Current` (42, 44). `RunCoroutine()` (linhas 58–59) com
   `[IteratorStateMachine(typeof(<RunCoroutine>d__5))]`, assinatura
   `private IEnumerator RunCoroutine()`. Classe dona `QAAutoPlayWorld`
   (linhas 3–61, `public class`, namespace `PWC.QA.Autoplay`): campos
   `_manager` QAAutoPlayManager `0x10`, `_allWorldBuildings`
   WorldBuildingType[] `0x18`, `_buildingsToPlay`
   List<WorldBuildingType> `0x20`; métodos ctor, `Run()` (linha 56,
   `public void`), `RunCoroutine()`. Closure `<>c__DisplayClass5_0`
   (linhas 5–13) com `<RunCoroutine>b__0(WorldBuilding x)`.
   **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
   (grep: 0/0, verificado no filho 020013cd). Os tipos `WorldBuilding`,
   `WorldBuildingLevel`, `WorldBuildingType` e `QAAutoPlayManager` aparecem
   sem namespaces declarados neste arquivo — não se estabelece por ele se
   são código de jogo ou de QA (U6). O que ele **não** mostra: nenhum byte
   de MoveNext, nenhum valor de estado, nenhuma ordem de espera, nenhum
   comportamento de término/erro/cancelamento/Dispose/Current/Reset, nenhum
   byte de factory/ctor, nenhuma evidência de que algo no jogo execute esta
   máquina.
6. **Busca de call sites (limitada)** — `RunCoroutine()` é privada sem
   chamador visível em `QAAutoPlayWorld.cs`; `Run()` tem corpo vazio no
   Cpp2IL, então seu conteúdo não é observável em `.cs`. Os arquivos QA
   vizinhos (`QAAutoPlayUtils.cs`, `QAAutoPlayLevel.cs`) não contêm
   `StartCoroutine` nem chamadas a `RunCoroutine`. Limite registrado: corpos
   Cpp2IL são vazios, então call sites não seriam visíveis nesses arquivos
   mesmo que existissem.
7. **Fila (rev 2210)** — registro do filho em `tasks_main.json` (SHA
   `c1c36dfa…`, igual à base verificada pelo coordenador): estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`, `scope.reason`: "Existing explicit QA/automation/lobby
   exclusion; retain inventory and review dependencies." Lido apenas; não
   modificado.
8. **Inputs externos** — HEAD checks feitos no filho 020013cd:
   `out/recon/il2cpp/libil2cpp.so` 404, `out/recon/il2cpp/
   global-metadata.dat` 404, `out/recon/il2cpp/metadata_methods.jsonl` 404.
   **Divergência:** a spec diz que `libil2cpp.so` está "404 on main (not
   versioned)"; o caminho antigo continua 404, mas o arquivo ESTÁ na main
   em `il2cpp_in/libil2cpp.so` (HEAD 200; commit d59ef7f3, SHA b63661fa…,
   conforme a BASE_NOTE do lote). **Neste filho o arquivo foi usado, só
   leitura, via Range**: headers ELF, tabela de jump e probe do MoveNext —
   e o probe confirma que os bytes do `.so` no repo batem com o `.bin` do
   censo. Sozinho ele não nomeia os 29 alvos BL sem `metadata_methods.jsonl`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 102 instr., método, janela, 23 calls sem metadata | `evidence/020013d2.json` | `00c43a01…` |
| Bytes da janela + desassembly capstone (513 instr.) | `evidence/020013d2.bin` | `536fb8b7…` |
| Classe/campos/métodos Cpp2IL, linhas; RunCoroutine privada | `evidence/QAAutoPlayWorld.cs` | `d41c9e10f…` |
| Jump table 9/9 + segmentos ELF | `evidence/jt.bin`, `evidence/elf_hdr.bin` | `05438fd3…` / `1a4d897c…` |
| Probe MoveNext no .so (file_offset verificado) | `evidence/so_probe.bin` | `b65db189…` |
| op_Equality `0x3ccb8d8` (casamento de endereço) | censo do filho 020013ce | `3a5b6be3…` |
| Estado pending, deps T022–T025, exclusão registrada | `tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote | `specs_batch-22.json` (entrada 020013d2) | re-verificado por download |
| Inputs externos 404 / libil2cpp.so em il2cpp_in | HEAD checks raw.githubusercontent.com (filho 020013cd) | — |

SHAs dos inputs externos fixados (ausentes no caminho registrado):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`.

## A exclusão de escopo registrada

A fila registra disposição `excluded_reimplementation_scope_only` com o
motivo "Existing explicit QA/automation/lobby exclusion; retain inventory
and review dependencies", e o censo concorda
(`scope_disposition: excluded_reimplementation_scope_only`). A exclusão é
**consistente** com o papel do dono (o runner de autoplay do mundo, no
namespace `PWC.QA.Autoplay`), mas **não está provada**: o próprio censo
cobre só 102/513 instruções e 23/89 call sites; os 66 call sites omitidos
alcançam 29 alvos distintos sem nome, incluindo um dispatch virtual (U1,
U2); os campos da máquina guardam objetos do mundo do jogo
(`WorldBuilding`, `WorldBuildingLevel`) cujos namespaces não aparecem no
arquivo do dono (U6); `RunCoroutine()` é privada sem chamador ou driver
localizado (U3). O propósito da máquina — rodar autoplay pelo mundo,
iterando prédios e níveis — toca inerentemente sistemas do jogo, então a
exclusão não pode ser verificada como não escondendo nada com a evidência
desta rodada. A resolução da jump table é um resultado positivo e
reutilizável para a re-revisão: os corpos de estado SÃO alcançáveis e seus
call sites estão enumerados aqui.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — identidade dos 29 alvos BL distintos sem nome nos corpos de
  estado. Resolve com: `metadata_methods.jsonl` + `global-metadata.dat`
  (`libil2cpp.so` já está no repo em `il2cpp_in/`).
- **U2** — alvo do dispatch virtual BLR em `0x21fd5cc` (slot de vtable,
  tipo em runtime). Resolve com: layout da vtable + identidade do objeto;
  observação em runtime se preciso.
- **U3** — quem chama `RunCoroutine()` (privada), se `Run()` a aciona, e
  como a máquina é acionada. Resolve com: busca de call sites em todo o
  código + contrato do driver/scheduler.
- **U4** — todo o lifecycle fora da janela de MoveNext: entrada/factory/
  ctor, estados/yields completos, término, erro, cancelamento, Dispose,
  Current, Reset, efeitos.
- **U5 — dependências T022/T023/T024/T025**: T024 pending sem reconciliação,
  T025 pending; T022/T023 não examinados. A certificação final depende
  deles; o trabalho delimitado **não** esperou a conclusão deles.
- **U6** — tipos compartilhados com sistemas de jogo: `WorldBuilding`,
  `WorldBuildingLevel`, `WorldBuildingType`, `QAAutoPlayManager` são código
  de jogo ou de QA? E quais dos callees em `0x2xxxxxx` são métodos de jogo
  que a reimplementação precisaria? Resolve com: namespaces declarados
  (`global-metadata.dat` / árvore DiffableCs completa) + identidades de U1.
- **U7** — fronteira QA/autoplay: nenhum `StartCoroutine` nos três arquivos
  QA examinados; o namespace é observação de nome, não evidência de runtime.
  Nenhuma afirmação de que seja uma coroutine Unity em execução.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o veredito

1. `metadata_methods.jsonl` + `global-metadata.dat` para nomear os 29 alvos
   BL sem nome; `libil2cpp.so` já está no repo em `il2cpp_in/` para os
   bytes dos callees (só leitura).
2. Layout da vtable para o dispatch virtual em `0x21fd5cc` + tipo do objeto
   em runtime.
3. Namespaces declarados de `WorldBuilding`, `WorldBuildingLevel`,
   `WorldBuildingType`, `QAAutoPlayManager` (U6).
4. Busca de call sites de `QAAutoPlayWorld.RunCoroutine`/`Run` em todo o
   código, para localizar o driver/scheduler.
5. Revisão independente deste veredito parcial, e depois da revisão futura
   completa quando U1/U2/U5/U6 se resolverem.

## Divergências encontradas

**Duas.** (1) A spec (e os `input_refs` da fila) afirma que `libil2cpp.so`
está "404 on main" em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo
continua 404, mas o arquivo está na main em `il2cpp_in/libil2cpp.so`
(HEAD 200; commit d59ef7f3, SHA b63661fa…, conforme a BASE_NOTE) — e foi
usado com sucesso nesta rodada. (2) **O censo está incompleto para este
filho**: cobre só 102/513 instruções e 23/89 call sites porque não seguiu
o BR da jump table em `0x21fcf9c` (edge kind `BR`, target null). A parte que
ele cobre está correta (taken 3 + RET batem com o capstone); a tabela foi
resolvida aqui (9/9) e a janela completa foi desmontada independentemente.
Todo o resto bateu: censo == spec (SHA, bytes, status); fila == spec (id,
dono, máquina, token, dependências, aceite); `.cs` do dono == dono/máquina
do censo e da fila, com SHA idêntico ao baixado no filho 020013cd.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão registrada, não certifica lifecycle. Qualquer leitura futura que
  trate os 53 taken / o fluxo medido como contrato de lifecycle completo
  contradiz a evidência registrada aqui (U4; 29 callees sem nome).
- O veredito partial mantém o filho pending; a re-revisão deve começar por
  U1 (nomes dos 29 BL) e U6 (namespaces de `WorldBuilding` etc.), usando a
  jump table e a lista de call sites já resolvidas aqui.
