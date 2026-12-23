# Veredicto de exclusao — 02001421 `<WaitNextFrame>d__4` — PARTIAL / NOT PROVEN

- **Filho:** `02001421` — `PWC.QA.RTA.RTATaskCoroutineBridge::<WaitNextFrame>d__4` (async, typedef 5151, MoveNext def idx 29135, token `0x060071d0`, rid 29136, slot 4, flags 481)
- **Veredito:** **partial** — `hidden_dependency_proof = NOT PROVEN`; checagens (a) e (b) nao fecharam; (c) e (d) fecharam. O filho segue pending.
- **Base:** main HEAD `5b583264`, tasks.json rev 2210, SHA `c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd` (re-verificada); PR #204 (lote 3) ainda aberta, nao mergeada.
- **Trabalhador:** batch-24-child-5-of-5; veredito local-only, sem escrita no GitHub, sem clone do repo, sem execucao de codigo do repo.

## O que foi medido

### 1. Censo de fluxo (verbatim)
- Arquivo: `out/recon/t026-flow-census/02001421.json` — SHA `32da641c45409bcdf4ebb7ba1a5a2c7e9c9d87cdc05bb8456e2076a4b74e2253` (bate com a spec), 27.462 bytes.
- Status `bounded_flow_only`, 110 instrucoes alcancaveis, janela MoveNext `0x2236948..0x2236b14`, 460 bytes, `capped: false`, `complete_body_proven: false`.
- Arestas: 119 no total — 106 fallthrough + 12 taken + 1 RET (`0x2236a50`). RET e nomeado separadamente, nunca contado como taken.
- 25 chamadas no censo; 7 com metadata_targets (todos delta 0x4000).
- Disposicao do censo: `excluded_reimplementation_scope_only`; escopo da fila: "Existing explicit QA/automation/lobby exclusion; retain inventory and review dependencies."

### 2. Desmontagem independente (capstone 5.0.7) do .bin verificado
- `.bin`: `out/recon/t026-flow-census/02001421.bin`, SHA `e22621f891fd22df9908875d264fa432bba0595e7a585fc59493ce96db3da756` (bate com `inspection.sha256`), 460 bytes.
- Desmontadas 115 instrucoes; 110/110 enderecos alcancaveis, 25/25 chamadas, 12/12 arestas taken — conjuntos identicos aos do censo.
- As 5 instrucoes extras sao todas `b #0x2236a70` inalcanaveis (`0x2236a5c`, `0x2236a60`, `0x2236a64`, `0x2236a68`, `0x2236a6c`), apos um branch incondicional, sem aresta do censo para elas. O alvo compartilhado `0x2236a70` E alcancavel. Nenhuma alegacao sobre por que o compilador as emitiu.
- ASM local: `02001421.asm.txt` (evidencia de apoio), SHA `38f5268d50b0ae90c1597b6d8a511f369a2ac2915fda1e8b364530a5db6adf8a`.

### 3. Forma do fluxo (shape apenas — NAO e contrato semantico)
- Esta maquina e o gemeo estrutural do filho 02001420 (mesma janela de 460 bytes, mesma forma de 25 chamadas, enderecos deslocados em 0x234).
- Entrada: prologo padrao em `0x2236948`; guarda lazy-init (flag em `0x2236954`, `tbnz` para `0x2236980`, senao 2x `BL 0x1b886e8`, flag em `0x223697c`).
- Despacho: estado em `[x19]` (`0x2236988`); `cbz` para `0x2236a04` (estado 0, caminho de resume); demais estados caem no caminho de entrada.
- Caminho de entrada (`0x2236994`): `BL` fabrica `<WaitNextFrame>g__EndOfFrame|4_0` (`0x2236518`, a maquina do filho 0200141f), depois `BL Run` (`0x2236254`); `cbz x0` para o helper nulo (`0x2236a54`); `Task.GetAwaiter` (`0x33cbf2c`); `TaskAwaiter.get_IsCompleted` (`0x3283b04`); `tbnz` para `0x2236a18`.
- Caminho de suspensao (`0x22369bc`): estado=0, awaiter armazenado em `+0x20` com write barrier, `BL 0x24d1530` (`0x22369fc`, x0 = builder+8, x1 = endereco do awaiter, x2 = state machine, x3 = tipo do builder), depois `b` para o epilogo.
- Caminho de resume (`0x2236a04`): restaura o awaiter de `+0x20`, zera, estado=-1; `0x2236a18`: `GetResult` (`0x3283bd0`), estado=-2, `SetResult` (`0x32849c0`), epilogo.
- Epilogo (`0x2236a48..0x2236a50`): restore + unico RET em `0x2236a50`.
- Handler compartilhado (`0x2236a70`): `cmp w1,#1`; `b.ne` para `0x2236b08` (caminho de excecao: `BL 0x1c4d150`, `BL 0x1914dc0`, ambos nao identificados); w1==1 chama `0x3f939e0` (__cxa_begin_catch), `0x1b886fc`, `0x1b88dac`, `0x3f939f0` (__cxa_end_catch), estado=-2, `SetException` (`0x3284a64`); o ramo `0x2236ae0` chama `0x3f93aa0` (__cxa_allocate_exception) e `0x3f93ab0` (__cxa_throw). Mesma forma do handler do 02001420.
- **O que isto NAO prova:** nenhum significado de estado, ordem de yield, comportamento de conclusao/erro/cancelamento, Dispose/Current/Reset, efeito de memoria, nem fronteira temporal. O que esta medido e o funil a jusante (fabrica + Run); quem chama `WaitNextFrame()` nao esta medido.

### 4. Chamadas identificadas (7 sites)
- `<WaitNextFrame>g__EndOfFrame|4_0` (fabrica, `0x2236518`, Assembly-CSharp, def idx 29120, token `0x060071c1`) — a maquina do filho 0200141f, chamada em `0x2236994`.
- `Run` (`0x2236254`, def idx 29115, token `0x060071bc`) — ponte da classe, chamada em `0x2236998`.
- `Task.GetAwaiter` (`0x33cbf2c`, mscorlib), `TaskAwaiter.get_IsCompleted` (`0x3283b04`), `TaskAwaiter.GetResult` (`0x3283bd0`), `AsyncTaskMethodBuilder.SetResult` (`0x32849c0`), `AsyncTaskMethodBuilder.SetException` (`0x3284a64`) — todos mscorlib.

### 5. Chamadas NAO identificadas (3 alvos, 3 sites) — checagem (a) ABERTA
- `0x24d1530` (site `0x22369fc`): decodifica como entrada real de funcao (`str x30` + prologo; `ldr x8,[x3,#0x38]`) em `libil2cpp.so`; **primeiras 4 instrucoes identicas as de `0x24d14b4` do irmao 02001420** (0x7c de distancia) — gemeo provavel, NAO provado. Sem hit em `.dynsym` (verificado nesta execucao). Chamado uma vez no ponto de suspensao, com (builder+8, endereco do awaiter, state machine) — posicao/argumentos consistentes com maquinaria de awaiter, NAO provado.
- `0x1c4d150` (site `0x2236b0c`): entrada real de funcao (`paciasp` + prologo) em `libil2cpp.so`; sem nome em metadados, censos irmaos ou `.dynsym` (verificado na execucao do 0200141b). Chamado uma vez no fim da regiao do handler.
- `0x1914dc0` (site `0x2236b10`): bytes no offset de arquivo `0x1910dc0` em `libil2cpp.so` NAO desmontam como AArch64; alvo dentro do prefixo de alta entropia `0x1914d6c..0x1922000` do segmento RX (medido na execucao do 0200141b). Identidade e comportamento desconhecidos.
- Helpers de runtime (10 sites): `0x1b886e8` x2, `0x1b88694` x1, `0x1b8885c` x3, `0x1b88980` x1, `0x1b886fc` x2, `0x1b88dac` x1 — shapes de piloto; semantica exata desconhecida (U5).
- Trampolins `__cxa` (5 sites): `0x3f939e0`/__cxa_begin_catch, `0x3f939f0`/__cxa_end_catch (x2), `0x3f93aa0`/__cxa_allocate_exception, `0x3f93ab0`/__cxa_throw — resolvidos via `.rela.plt` (R_AARCH64_JUMP_SLOT, tipo 1026) na execucao do 0200141b; nao sao codigo de jogo.

### 6. Owner .cs (verificado)
- Arquivo: `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTATaskCoroutineBridge.cs` — SHA `c33931152498c2407e302ef67ace852b425341e9b6e5ba51ba861ac241ee1ad3`, 4.792 bytes (mesmo arquivo dos filhos 0200141e/0200141f/02001420, re-verificado).
- Namespace `PWC.QA.RTA` (linha 1); classe `public static class RTATaskCoroutineBridge` (linha 3).
- `<WaitNextFrame>d__4` struct linhas 94–105: campos `<>1__state` (linha 96, `0x0`), `<>t__builder` `AsyncTaskMethodBuilder` (linha 97, `0x8`), `<>u__1` `TaskAwaiter` (linha 98, `0x20`); `MoveNext()` vazio (linha 100); `SetStateMachine` `[DebuggerHidden]` (linhas 102–103). Offsets sao valores de exibicao do Cpp2IL, nao verificados contra metadados.
- Funcao de inicio: `WaitNextFrame()` linhas 163–164, `[AsyncStateMachine(typeof(<WaitNextFrame>d__4))]`, public static, retorna `Task`, corpo vazio no Cpp2IL. **A funcao de inicio sozinha NAO certifica a coroutine.**
- Membros da ponte: `_runner` (`RTACoroutineRunner`, linha 146); `EnsureRunner_Internal` (156); `Run(IEnumerator)` (158); `WaitEndOfFrame()` (160–161); `Wrapper_Internal` (166–167).
- `StartCoroutine`: 0 ocorrencias no arquivo. Nenhum caller de `WaitNextFrame()` visivel em nenhum arquivo consultado nesta execucao — checagem (b) ABERTA. O que a maquina mede e o funil a jusante (fabrica do 0200141f + Run), nao quem a chama.

### 7. file_offset (re-derivado do proprio censo)
- Delta 0x4000 confirmado pelos 7 metadata_targets DESTE filho (todos 0x4000). MoveNext file_offset `0x2232948`. Nenhum delta global copiado.

### 8. Inventario de corrotinas
- `out/recon/tasks/T032/coroutines.jsonl`, SHA `cd2f04fb27ca363c6543cba4867b63eb77d5c19df405cce37f2718d9eb4e2601` (bate com o input_ref da fila), 87.603 bytes. Entrada concorda: owner, metodo `WaitNextFrame`, state machine `<WaitNextFrame>d__4`, vaddr `0x2236948`, 460 bytes, `wait_calls []`, `callee_count: 2` (fabrica + Run; o censo completo lista 25 call sites).

## Checagem central — dependencias ocultas

| Checagem | Resultado | Evidencia |
|---|---|---|
| (a) callees alcancam codigo de jogo? | **NAO FECHOU** | 3 alvos nao identificados (U1); `0x1914dc0` em regiao indecodificavel (U2) |
| (b) acionada por codigo de jogo ou so pelo harness de QA? | **NAO FECHOU** | Nenhum caller de `WaitNextFrame()` estabelecido; sem indice de call graph local |
| (c) tipos/campos compartilhados com sistemas de jogo? | FECHOU | Apenas `<>1__state` (int), `<>t__builder` (AsyncTaskMethodBuilder), `<>u__1` (TaskAwaiter) |
| (d) motivo registrado bate com bytes + .cs? | FECHOU | Namespace `PWC.QA.RTA`; `RECON_COROUTINES.md` linha 28 documenta a exclusao de `PWC.QA.*`/`RTA*` |

## Divergencias
- **D1** — A spec diz que `libil2cpp.so` esta "404 on main" em `out/recon/il2cpp/libil2cpp.so`. Esse caminho ESTA 404, mas o arquivo ESTA na main em `il2cpp_in/libil2cpp.so` (commit d59ef7f3, 200, 74.680.624 bytes, SHA `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`, verificado por download na execucao do 0200141b). Caminho da spec desatualizado.
- **D2** — Nao e divergencia: 115 vs 110 instrucoes explicadas pelos 5 stubs `b #0x2236a70` inalcanaveis; conjuntos alcancaveis identicos (110/110).

## Unknowns principais
- **U1** — Identidades de `0x24d1530` (gemeo provavel de `0x24d14b4`, nao provado), `0x1c4d150` e `0x1914dc0`; sem nome nem comportamento; nenhuma prova de que nao sao codigo de jogo. Resolve-se com `metadata_methods.jsonl` + `global-metadata.dat` (ambos 404 na main; so no PC/Drive do usuario).
- **U2** — O que a chamada a `0x1914dc0` faz (regiao indecodificavel estaticamente).
- **U3** — Quem chama `WaitNextFrame()`/`Run()` e se algo no jogo (e nao so o harness QA/RTA) aciona esta maquina. Resolve-se com indice de call graph + observacao em runtime; fora do escopo estatico deste filho.
- **U4** — Regioes de excecao completas e corpos completos (`complete_body_proven=false`, `exception_edges_recovered=false`).
- **U5** — Semantica exata dos 6 helpers de runtime (`0x1b886e8`, `0x1b88694`, `0x1b8885c`, `0x1b88980`, `0x1b886fc`, `0x1b88dac`).
- **U6** — `.ctor`, Dispose, SetStateMachine alem dos stubs vazios do Cpp2IL.
- **U7** — Dependencias T022/T023/T024/T025 (nenhum registro examinado nesta execucao; T024/T025 sao bloqueadores segundo a aceitacao do pai).
- **U8** — Cobertura global: este registro cobre exatamente uma maquina; nada sobre os outros 448 filhos, 458 eventos ou 1147 candidatos de closure.

## Entradas externas ausentes (confirmado)
- `out/recon/il2cpp/global-metadata.dat` — 404 na main; so no PC/Drive.
- `out/recon/il2cpp/metadata_methods.jsonl` — 404 na main; so no PC/Drive.
- `reports/recon/loading_fade_contract.json` — listado como input_ref; NAO consultado; nao dependido.
- Correcao: `il2cpp_in/libil2cpp.so` — 200 na main, PRESENTE (ver D1); uso somente-leitura. O arquivo baixado fica na area de evidencia do lote para os demais filhos e e removido ao fim do lote (ver `result.json`, `evidence_provenance`).

## Gate de aceitacao
- **NAO ATENDIDO** — e nao alegavel a partir da evidencia desta execucao. A aceitacao do pai exige entrada e todos os estados/yields, conclusao/erro/cancelamento/Dispose/Current/Reset, efeitos de memoria/callback/dependencia e fronteiras temporais com bytes fixados e revisao independente. Este registro mede apenas os bytes e a forma do fluxo de MoveNext; nao certifica nenhum comportamento de ciclo de vida, e a propria revisao de exclusao esta incompleta (`hidden_dependency_proof = NOT PROVEN` em (a) e (b)). A aceitacao documentada para este filho e SOMENTE VEREDITO: a exclusao registrada, as checagens que fecharam, as que nao fecharam e os unknowns explicitos. Este registro NAO e contrato de ciclo de vida e NAO certifica a maquina.
- Revisao independente: pendente (fila: attempts=[], review=null). Este registro e saida do trabalhador aguardando revisao independente; nao fecha o filho.

## Gate mecanico (aplicado antes de terminar)
- Todo endereco citado e instrucao real (verificado contra a desmontagem capstone e o censo: 110/110, 25/25, 12/12).
- Toda linha .cs citada e declaracao (nenhuma linha `[DebuggerHidden]`/branca citada como declaracao; `SetStateMachine` `[DebuggerHidden]` e citado apenas como tal).
- Contagem strict taken vs RET: 106 fallthrough + 12 taken + 1 RET = 119; RET nomeado separadamente, nunca contado como taken.
- Metadados do censo copiados verbatim (method, inspection, calls/metadata_targets), nunca re-digitados; `file_offset` re-derivado do delta dos 7 metadata_targets deste filho.
- Nenhum hex escrito a mao na prosa (todos os valores vieram de saidas de ferramentas ou do censo).
