# Notas — T026/STATE_MACHINE/0200141b (filho 1/5 do lote 24)

Máquina: `<WaitUntilAsync>d__1`, typedef 5145, token `0x0200141b`,
dono `PWC.QA.RTA.RTATasksUtils`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL — a revisão da exclusão não fecha.**
`hidden_dependency_proof: NOT PROVEN`. O motivo de exclusão registrado
bate com o dono e com a exclusão documentada de QA/RTA, mas 13 alvos de
`BL` distintos (18 call sites) não têm identidade em nenhuma evidência
consultada, e um deles (`0x1914dc0`) aponta para uma região do
`libil2cpp.so` que não desmonta como código AArch64. O filho segue
pending. Nenhum contrato de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/0200141b.json` (62.445 bytes,
   SHA `3cea3e39a0df42bfbbcbe5f041feda46b774e3dadd0985c0cb2f66ee7b348aeb`,
   igual à spec): status `bounded_flow_only`, `semantic_completion:
   false`, `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 29111, token `0x060071b8`, rid 29112,
   slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x2235bdc`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de
   inspeção `0x2235bdc..0x2236098`, 1212 bytes, `next_metadata_start
   0x2236098`, `capped: false`, `complete_body_proven: false`.
   Fluxo: 283 instruções alcançáveis, 306 arestas (271 fallthrough +
   34 taken + 1 RET), 58 calls, `unknown_control: []`,
   `exception_edges_recovered: false`.
2. **Bin do censo** — `out/recon/t026-flow-census/0200141b.bin`
   (1212 bytes, SHA
   `a7f7e4ba795fb7ab137ad84d17ac200eee0976ad222e538b25a5b17f7202ccde`,
   igual a `inspection.sha256`): desmontado nesta rodada com
   **capstone 5.0.7** (ferramenta de sistema — não é código do repo).
   Desassembly salvo em `0200141b.asm.txt` (SHA
   `b341bdabe464767ee13bf5952f3e1916cbaf609774da95ef5f3c6862b55e737f`).
   Cruzamento com o censo: **283/283 endereços alcançáveis, 58/58
   calls, 34/34 taken edges idênticos**. O desassembly tem 303
   instruções; as 20 a mais são todas `b #0x2235fd8` sem aresta de
   entrada no censo (`0x2235d5c`, `0x2235d60`, `0x2235f90..0x2235fd4`) —
   inalcançáveis segundo o censo; o alvo compartilhado `0x2235fd8` É
   alcançável. **RET: exatamente 1**, em `0x2235f74`, nomeado
   separadamente e nunca contado como taken (contagem strict:
   271 fallthrough + 34 taken + 1 RET = 306).
3. **file_offset (delta re-derivado do próprio filho)** — os 7
   `metadata_targets` deste censo dão todos delta `0x4000`
   (`Object..ctor`, `<WaitUntilAsync>g__CheckPredicates|0` ×2,
   `SafeDelayAsync`, `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`,
   `TaskAwaiter.GetResult`). Nenhum delta global foi copiado.
   `MoveNext`: vaddr `0x2235bdc` → file_offset `0x2231bdc`. O mesmo
   delta foi aplicado a cada entrada de `calls[]` (marcado como
   verbatim quando veio de `metadata_targets`, derivado quando não).
4. **Callees identificados (7 sites)** — `Object..ctor` (`mscorlib`,
   `0x339a46c`), `Task.GetAwaiter` (`mscorlib`, `0x33cbf2c`),
   `TaskAwaiter.get_IsCompleted` / `GetResult` (`mscorlib`,
   `0x3283b04` / `0x3283bd0`), `SafeDelayAsync` (irmão QA RTA
   `0200141a`, `0x2234fbc`), `<WaitUntilAsync>g__CheckPredicates|0`
   (irmão QA RTA `02001419`, `0x2235314`, ×2). Nenhum deles é código
   de jogo.
5. **Helpers de runtime `0x1b88xxx` (33 sites)** — `0x1b886e8` ×8
   (lazy class-init), `0x1b88694` ×8 (write barrier), `0x1b88970` ×1
   (alocação), `0x1b88980` ×7 (caminho de falha/nulo), `0x1b8885c` ×5
   (caminho de exceção), `0x1b886fc` ×3 e `0x1b88dac` ×1 (entradas de
   jump table: a primeira palavra é um `b` incondicional). Papéis por
   forma, como no piloto; internos não medidos.
6. **Trampolins GOT resolvidos (5 sites)** — leitura somente-leitura
   do `libil2cpp.so` (SHA `b63661fa…`, 74.680.624 bytes, baixado de
   `il2cpp_in/` e removido da área de trabalho após a inspeção):
   `.rela.plt` (R_AARCH64_JUMP_SLOT) resolve `0x3f939e0` →
   `__cxa_begin_catch`, `0x3f939f0` → `__cxa_end_catch`,
   `0x3f93aa0` → `__cxa_allocate_exception`, `0x3f93ab0` →
   `__cxa_throw` — helpers de exceção do C++ ABI (libc++abi), não
   código de jogo. Os 4 slots GOT contêm estaticamente `0x3f939a0`
   (o resolver preguiçoso); os nomes vêm da relocação. Varredura de
   `.dynsym` (2465 entradas): **0 acertos** para qualquer dos 13
   alvos não identificados. O `libil2cpp.so` foi baixado uma vez
   para o lote 24 e mantido na área de evidência para os demais
   filhos do lote; será removido ao fim do lote (o SHA está
   registrado e o arquivo pode ser baixado de novo de `il2cpp_in/`).
7. **Alvos NÃO identificados (13 distintos, 18 sites)** — sem
   `metadata_targets` neste censo e também vazios nos censos irmãos
   `02001419` e `0200141a` re-conferidos: `0x1914dc0` ×1,
   `0x1c4d150` ×1, `0x23e299c` ×2, `0x23e3838` ×1, `0x2fda800` ×2,
   `0x2fc0e34` ×2, `0x2fc0e64` ×2, `0x3077750` ×1, `0x3077980` ×1,
   mais os 4 trampolins `__cxa` (resolvidos, item 6). Doze dos 13
   desmontam como entrada de função ou trampolim GOT no
   `libil2cpp.so` (inclusive dois pares de prólogos gêmeos:
   `0x23e299c`/`0x23e3838` e `0x3077750`/`0x3077980`), em posições
   compatíveis com maquinaria de awaiter/builder — **compatível com
   a forma, não provado**. `0x1914dc0` NÃO desmonta: os bytes no
   file offset `0x1910dc0` (64 bytes a partir de
   `b32213e27aa84157…`) não são código AArch64, e todo o prefixo
   `0x1914d6c..0x1922000` do segmento RX rende 0–4 instruções por
   256 bytes, contra 64/64 a partir de `0x1922000`. Nenhuma afirmação
   é feita sobre o que essa região é; só que o alvo da chamada é
   estaticamente indecodificável.
8. **Fluxo observado (só forma, sem contrato semântico)** —
   entrada com prólogo e guarda lazy-init; despacho por estado em
   `0x2235c70` (`cbz` → estado 0 em `0x2235cc0`; `cmp #1, b.eq` →
   estado 1 em `0x2235ca8`; `cmp #2, b.ne` → `0x2235cd8`, caminho de
   entrada inicial; estado 2 em `0x2235c90`). Estados 0/1/2 restauram
   awaiters de `+0x50`/`+0x58`, gravam estado −1 e seguem para
   `0x2235d8c` / `0x2235dc8` / `0x2235e28`. A entrada inicial
   (`0x2235cd8`) aloca o display class, copia `predicate`/`predicateAsync`,
   calcula `step = checkIntervalMilliseconds / 1000.0f` (literal
   `0x447a0000`) e `timer = 0.0f`. O laço (`0x2235d64`) chama
   `CheckPredicates`; o caminho de delay (`0x2235d9c`) chama
   `SafeDelayAsync` e acumula o timer; o caminho de timeout
   (`0x2235de0`) reavalia os predicados. Pontos de suspensão com
   estado 0/1/2 e epílogo compartilhado com o único RET em
   `0x2235f74`. A forma de conclusão (estado −2, limpeza de `+0x38`,
   `BL 0x3077750`) é registrada por posição, sem nomear o alvo.
   A região compartilhada `0x2235fd8` é o handler alcançado pelos
   stubs `b` e pelos caminhos de exceção (`BL 0x1c4d150` e
   `BL 0x1914dc0` no fim).
9. **.cs do dono — EXISTE e foi lido** — `RTATasksUtils.cs`
   (2.681 bytes, SHA
   `9521e9ade2d62f308ad70ad10667faabac1ce7829914d8fe3e74eda6ffd931cf`):
   namespace `PWC.QA.RTA` (linha 1), `public static class
   RTATasksUtils` (linha 3). Struct `<WaitUntilAsync>d__1`
   (linhas 51–70): campos `<>1__state`, `<>t__builder`
   (`AsyncTaskMethodBuilder<Boolean>`), `predicate`
   (`Func<Boolean>`), `predicateAsync` (`Func<Task`1<Boolean>>`),
   `checkIntervalMilliseconds`, `<>8__1` (display class), `timeout`,
   `<timer>5__2`, `<step>5__3`, `<>u__1`
   (`TaskAwaiter<Boolean>`), `<>u__2` (`TaskAwaiter`) — offsets
   exibidos pelo Cpp2IL, não verificados contra metadados.
   `MoveNext()` vazio (linha 65), `SetStateMachine`
   `[DebuggerHidden]` (linhas 67–68). Função de início
   `WaitUntilAsync(...)` (linhas 76–77) com
   `[AsyncStateMachine(typeof(<WaitUntilAsync>d__1))]`, assinatura
   com defaults (`predicate = null`, `predicateAsync = null`,
   `checkIntervalMilliseconds = 10`). **Nenhuma menção a
   `StartCoroutine`/`StopCoroutine` em todo o arquivo** (grep: 0) —
   a máquina é Task-based, e nada no arquivo mostra quem a aciona.
   Nenhum caller visível: o arquivo contém só `RTATasksUtils` e
   suas máquinas aninhadas (`CheckPredicates` 02001419 e
   `SafeDelayAsync` 0200141a no mesmo arquivo).
10. **Fila (rev 2210)** — registro lido em `tasks_main.json` (SHA
    `c1c36dfa…`): estado `pending`, dependências
    `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
    `scope.reason`: "Existing explicit QA/automation/lobby exclusion;
    retain inventory and review dependencies." Lido apenas; não
    modificado.
11. **Exclusão documentada (cheque d fecha)** —
    `docs/RECON_COROUTINES.md` linha 28: "As 80 corrotinas de
    QA/automacao (`PWC.QA.*`, `RTA*`) e as demos de lobby
    (`LobbyHelloWorld`) ficam **excluidas da reimplementacao**."
    (8.909 bytes, SHA `763bf4e8…`, igual ao `input_ref` da fila).
    O dono `PWC.QA.RTA` cai exatamente nessa exclusão.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo: status, 283 instr., 1212 B, método, janela | `out/recon/t026-flow-census/0200141b.json` | `3cea3e39…` |
| Bin + desassembly (esta rodada) | `out/recon/t026-flow-census/0200141b.bin` + `0200141b.asm.txt` | `a7f7e4ba…` / `b341bdab…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATasksUtils.cs` | `9521e9ad…` |
| Exclusão QA/RTA documentada, linha 28 | `docs/RECON_COROUTINES.md` | `763bf4e8…` |
| Irmãos com os mesmos alvos sem metadados | `out/recon/t026-flow-census/02001419.json`, `0200141a.json` | `ce261b91…` / `49c9c919…` |
| Prólogos, `.rela.plt`, `.dynsym`, região indecodificável | `il2cpp_in/libil2cpp.so` | `b63661fa…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 24 | `batch-20-24/specs_batch-24.json` | lido |
| Base (HEAD, revisão, PR #204 aberta) | `batch-20-24/BASE_NOTE.md` | lido |

SHAs dos inputs externos fixados: `global-metadata.dat`
`1ea14cf5…` (404), `metadata_methods.jsonl` `7d6a73ce…` (404).
`T032/coroutines.jsonl` e `loading_fade_contract.json` não foram
consultados nesta rodada. `AVATAR_WORLD_MASTER_PLAN.md` foi consultado
só por grep (nenhuma menção a `WaitUntilAsync`/`RTATasksUtils`).

## A checagem central, por item

- **(a) callees alcançam código de jogo? — NÃO FECHA.** 7 sites
  identificados (mscorlib + 2 irmãos QA RTA) e 5 sites resolvidos
  para helpers `__cxa_*` não são código de jogo; mas 13 alvos
  distintos (18 sites) seguem sem identidade, incluindo `0x1914dc0`
  (alvo indecodificável) e `0x1c4d150` (função sem nome) no caminho
  de exceção. A forma (posições de awaiter/builder, prólogos gêmeos)
  é compatível com maquinaria async, mas forma não é prova.
- **(b) acionada por código de jogo ou só pelo harness de QA? —
  NÃO FECHA.** Nenhum caller visível no `.cs` do dono; nenhuma
  evidência de acionamento nesta rodada.
- **(c) tipos/campos compartilhados com sistemas de jogo? —
  NÃO FECHA.** Os predicados (`Func<Boolean>`,
  `Func<Task`1<Boolean>>`) são fornecidos pelo chamador; os alvos
  concretos não foram resolvidos.
- **(d) motivo registrado bate com bytes + .cs? — FECHA.** Dono
  `PWC.QA.RTA`, exclusão documentada em `RECON_COROUTINES.md:28`,
  motivo da fila idêntico.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — identidade dos 13 alvos `BL` sem metadados (9 sem nome
  mesmo após prólogos/`.rela.plt`/`.dynsym`; 4 resolvidos para
  `__cxa_*`). Resolve com: `metadata_methods.jsonl` +
  `global-metadata.dat` (404, só no PC/Drive).
- **U2** — o que faz a chamada a `0x1914dc0` (alvo estaticamente
  indecodificável). Resolve com: observação em runtime ou
  recuperação da decodificação da região.
- **U3** — entrada/acionamento: quem chama `WaitUntilAsync`, com
  quais predicados, e se algo no jogo aciona a máquina.
- **U4** — alvos/efeitos/exceções dos predicados fornecidos pelo
  chamador.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos 7 helpers de runtime `0x1b88xxx`.
- **U7** — `.ctor`/Dispose/Current/Reset/`SetStateMachine` sem
  janelas medidas nesta rodada.
- **U8 — dependências T022/T023/T024/T025**: T024 sem reconciliação
  e T025 parcial (blockers do aceite do pai); T022/T023 não
  examinados. A certificação final depende deles; o trabalho
  delimitado **não** esperou a conclusão deles.
- **U9** — cobertura global: este registro cobre exatamente 1 das
  449 máquinas.

## Divergências encontradas

- **D1** — a spec diz `libil2cpp.so` "404 on main" em
  `out/recon/il2cpp/libil2cpp.so`. O caminho está mesmo 404, mas o
  arquivo ESTÁ no repo em `il2cpp_in/libil2cpp.so` (commit d59ef7f3,
  200, 74.680.624 bytes, SHA `b63661fa…`, verificado por download).
  Caminho da spec desatualizado; a ausência no caminho antigo está
  correta.
- **D2** — `AVATAR_WORLD_MASTER_PLAN.md` baixado do main tem SHA
  `de0a67c3…` (57.766 bytes), diferente do `input_ref` da fila
  (`7c2bd4db…`): o arquivo mudou no main depois do snapshot da fila
  (ou o main avançou além do HEAD `5b583264`). Só contexto; nada do
  veredito depende dele.
- **D3** — não é divergência: 303 instruções desmontadas vs 283
  alcançáveis no censo = os 20 stubs `b #0x2235fd8` inalcançáveis;
  os conjuntos alcançáveis batem 283/283.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  deste filho depende dela, e o aceite do pai (T026) continua
  bloqueado por T024/T025 e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro é um veredito
  parcial de exclusão, não um contrato de lifecycle. A exclusão
  está documentada e o cheque (d) fecha, mas a prova de que ela não
  esconde dependência exigida **não** foi feita e depende dos
  metadados ausentes (U1/U8) e do alvo indecodificável (U2).
- O `libil2cpp.so` baixado para as checagens somente-leitura foi
  mantido na área de evidência do lote 24 para os demais filhos e
  será removido ao fim do lote; o SHA está registrado e o arquivo
  pode ser baixado de novo de `il2cpp_in/`.
