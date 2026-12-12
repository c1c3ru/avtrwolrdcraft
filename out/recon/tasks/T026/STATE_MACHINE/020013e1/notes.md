# Notas — T026/STATE_MACHINE/020013e1 (filho 3/5 do lote 22)

Máquina: `<ResetWorld>d__32`, typedef 5087, token `0x020013e1`,
dono `PWC.QA.RTA.RTAPanelUIHandler`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A exclusão registrada é consistente com o que bytes
+ `.cs` mostram: `ResetWorld` async void esconde o painel, aguarda
`ResetWorldAsync_Internal` (método da mesma classe QA) e mostra o painel
de volta; as demais chamadas resolvidas são só mscorlib. Mas a prova de
que nenhuma dependência exigida está escondida **não fecha**: 14 dos 22
alvos BL não têm alvo de metadados e não podem ser nomeados sem
`metadata_methods.jsonl` (404 no main), e o interior do método aguardado
é o filho irmão 020013e2, não examinado neste registro. O filho segue
pending. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013e1.json` (24.628 bytes,
   SHA `3daf435b2df72cd7bfc851d0997e4d9dd3c3faae615490223c6eca39ac28442b`,
   verificado antes do uso; bate com a spec: 400 bytes, 95 instruções,
   `bounded_flow_only`): método MoveNext, `method_definition_index`
   28929, token `0x06007102`, rid 28930, slot 4, flags 481,
   `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, vaddr igual ao início da janela de inspeção,
   `body_status: UNKNOWN_not_recovered_by_inventory` (ressalva de
   leitura do inventário, ver Divergências). Janela de inspeção até o
   próximo início de metadados, `capped: false`,
   `complete_body_proven: false`, `semantic_completion: false`,
   `can_accept_machine: false`.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013e1.bin`
   (400 bytes, SHA `fe5d9ffca2fd0492803305f26b96cfaa9a7213419fa6b3be89ce7fd600a67796`,
   verificado contra `inspection.sha256` antes de desmontar). Desmontado
   com capstone 5.0.7 (ARM64 little-endian): 100 instruções lineares,
   das quais 95 são as alcançáveis do censo. Contagem estrita conferida
   por programa: 10 taken, 1 RET (nunca contado como taken), 22 BL,
   0 BLR. Todos os 10 sítios taken conferem com instruções reais de
   desvio no capstone, e os 22 sítios/alvos BL conferem com a lista
   `calls` do censo. As 5 instruções lineares fora do conjunto
   alcançável decodificam como `b` para o início do caminho de exceção
   e nenhum arco do censo as atinge (ver U6). O último BL da janela cai
   fora dela, no `exclusive_stop` (ver listagem).
3. **Chamadas resolvidas vs. não resolvidas** — 8 de 22 BL têm
   `metadata_targets`: `RTAPanelUIHandler.HidePanel`,
   `RTAPanelUIHandler.ResetWorldAsync_Internal`,
   `RTAPanelUIHandler.ShowPanel`, `Task.GetAwaiter`,
   `TaskAwaiter.get_IsCompleted`, `TaskAwaiter.GetResult`,
   `AsyncVoidMethodBuilder.SetResult`,
   `AsyncVoidMethodBuilder.SetException`. Delta `file_offset`:
   0x4000 em 8/8 (medido a partir dos `metadata_targets` do próprio
   filho). Os outros 14 BL não têm alvo de metadados e não foram
   nomeados. O `file_offset` de MoveNext é o vaddr menos 0x4000, e os
   `file_offset`s dos 14 BL sem metadados usam o mesmo delta do próprio
   filho, marcados como derivados (não fixados por metadados) no
   `result.json`.
4. **Fluxo observado (só o que os bytes mostram)** — prólogo com um
   guarda de inicialização estática; despacho de estado no campo em
   offset 0x0 (`cbz` para o caminho de retomada quando o estado é 0);
   caminho de entrada: lê o dono (`<>4__this`, offset 0x28), chama
   `HidePanel`, chama `ResetWorldAsync_Internal` e aguarda a `Task`
   devolvida (um único `await`: GetAwaiter / get_IsCompleted /
   GetResult); caminho de retomada: `GetResult`, chama `ShowPanel`;
   escritas de estado 0 (suspensão), -1 (retomada), -2 (conclusão);
   epílogo único com um só RET; caminho de exceção com SetException
   ou cauda de re-lançamento. Os offsets de campo do `.cs` (0x0 estado,
   0x8 builder, 0x28 dono, 0x30 awaiter) batem com o endereçamento nos
   bytes. Nenhuma tabela de estados semântica foi construída: 14 alvos
   e o interior de `ResetWorldAsync_Internal` são desconhecidos.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelUIHandler.cs`
   (3.552 bytes, 117 linhas, SHA
   `32bc7a757380dc9089dc718bbaf439f3d75e0f883c86d54d2049d037e97afb0a`):
   namespace `PWC.QA.RTA`; classe `RTAPanelUIHandler` herdando de
   `RTAMonoBehaviour`; struct `[CompilerGenerated]`
   `<ResetWorld>d__32 : IAsyncStateMachine` (linhas 6–18) com campos
   `<>1__state` (int, 0x0), `<>t__builder`
   (AsyncVoidMethodBuilder, 0x8), `<>4__this` (RTAPanelUIHandler,
   0x28), `<>u__1` (TaskAwaiter, 0x30); `MoveNext()` vazio (linha 13);
   `SetStateMachine` com `[DebuggerHidden]` e vazio (linha 16);
   `ResetWorld()` com `[AsyncStateMachine]` (linhas 85–86), corpo
   vazio no Cpp2IL; **nenhuma menção a `StartCoroutine`** (0
   ocorrências) — e nem faria sentido: é async void, não coroutine;
   **nenhum chamador de `ResetWorld` visível no arquivo**. O mesmo
   arquivo declara as máquinas irmãs `<ResetWorldAsync_Internal>d__21`
   (linhas 21–32; builder `AsyncTaskMethodBuilder`, awaiter em 0x20;
   `ResetWorldAsync_Internal()` privado e estático, linhas 88–89) e
   `<ShowPanel>d__19` (linhas 35–46; `ShowPanel()` público e estático,
   linhas 101–102). Campos do dono: referências às quatro páginas de
   configurações (`_storePage`, `_levelsPage`, `_allTestsPage`,
   `_logsPage`), controles de timescale e botões (`_playPauseButton`,
   `_stopButton`), sprites e `_currentSettingsPage`; constantes
   `RESOURCES_PATH = "RTA/RTAPanelCanvasUI"` (linha 48),
   `MIN_TIMESCALE = 1` (linha 49), `MAX_TIMESCALE = 10` (linha 50).
   Registrados só como nomes/offsets — nenhum comportamento foi medido
   a partir deles.
6. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`
   (SHA `c1c36dfa…`, igual à base verificada pelo coordenador): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.

## Listagem de desassembly (capstone 5.0.7, base no início da janela)

```
0x22001a8 stp x20, x19, [sp, #0x10]
0x22001ac adrp x20, #0x44fd000
0x22001b0 ldrb w8, [x20, #0x5ca]
0x22001b4 mov x19, x0
0x22001b8 tbnz w8, #0, #0x22001d0
0x22001bc adrp x0, #0x41d3000
0x22001c0 ldr x0, [x0, #0xae0]
0x22001c4 bl #0x1b886e8
0x22001c8 mov w8, #1
0x22001cc strb w8, [x20, #0x5ca]
0x22001d0 str xzr, [sp, #8]
0x22001d4 ldr w8, [x19]
0x22001d8 cbz w8, #0x2200244
0x22001dc ldr x0, [x19, #0x28]
0x22001e0 cbz x0, #0x2200288
0x22001e4 bl #0x2200024
0x22001e8 bl #0x21ffe9c
0x22001ec cbz x0, #0x220028c
0x22001f0 mov x1, xzr
0x22001f4 bl #0x33cbf2c
0x22001f8 str x0, [sp, #8]
0x22001fc add x0, sp, #8
0x2200200 mov x1, xzr
0x2200204 bl #0x3283b04
0x2200208 tbnz w0, #0, #0x2200258
0x220020c str wzr, [x19]
0x2200210 ldr x8, [sp, #8]
0x2200214 mov x0, x19
0x2200218 str x8, [x0, #0x30]!
0x220021c mov x1, xzr
0x2200220 bl #0x1b88694
0x2200224 adrp x8, #0x41d3000
0x2200228 ldr x8, [x8, #0xae0]
0x220022c add x0, x19, #8
0x2200230 ldr x3, [x8]
0x2200234 add x1, sp, #8
0x2200238 mov x2, x19
0x220023c bl #0x24e2020
0x2200240 b #0x220027c
0x2200244 ldr x8, [x19, #0x30]
0x2200248 mov w9, #-1
0x220024c str x8, [sp, #8]
0x2200250 str xzr, [x19, #0x30]
0x2200254 str w9, [x19]
0x2200258 add x0, sp, #8
0x220025c mov x1, xzr
0x2200260 bl #0x3283bd0
0x2200264 bl #0x21ffc88
0x2200268 mov w8, #-2
0x220026c str w8, [x19], #8
0x2200270 mov x0, x19
0x2200274 mov x1, xzr
0x2200278 bl #0x3284328
0x220027c ldp x20, x19, [sp, #0x10]
0x2200280 ldr x30, [sp], #0x20
0x2200284 ret 
0x2200288 bl #0x1b88980
0x220028c bl #0x1b88980
0x2200290 b #0x22002a8
0x2200294 b #0x22002a8
0x2200298 b #0x22002a8
0x220029c b #0x22002a8
0x22002a0 b #0x22002a8
0x22002a4 b #0x22002a8
0x22002a8 mov x20, x0
0x22002ac cmp w1, #1
0x22002b0 b.ne #0x2200328
0x22002b4 mov x0, x20
0x22002b8 bl #0x3f939e0
0x22002bc mov x20, x0
0x22002c0 adrp x0, #0x41ae000
0x22002c4 ldr x0, [x0, #0xd8]
0x22002c8 bl #0x1b886fc
0x22002cc ldr x8, [x20]
0x22002d0 ldr x1, [x8]
0x22002d4 bl #0x1b88dac
0x22002d8 tbz w0, #0, #0x2200300
0x22002dc ldr x20, [x20]
0x22002e0 bl #0x3f939f0
0x22002e4 mov w8, #-2
0x22002e8 str w8, [x19], #8
0x22002ec mov x0, x19
0x22002f0 mov x1, x20
0x22002f4 mov x2, xzr
0x22002f8 bl #0x3284498
0x22002fc b #0x220027c
0x2200300 mov w0, #8
0x2200304 bl #0x3f93aa0
0x2200308 ldr x8, [x20]
0x220030c str x8, [x0]
0x2200310 adrp x1, #0x3f99000
0x2200314 add x1, x1, #0xd88
0x2200318 mov x2, xzr
0x220031c bl #0x3f93ab0
0x2200320 mov x20, x0
0x2200324 bl #0x3f939f0
0x2200328 mov x0, x20
0x220032c bl #0x1c4d150
0x2200330 bl #0x1914dc0
```

## A checagem central, item a item

- **(a) Callees alcançam código de jogo? — NÃO FECHA.** 8/22 resolvidos,
  todos QA/mscorlib, nenhum de jogo — incluindo o produtor da `Task`
  (`ResetWorldAsync_Internal`, mesma classe QA). Mas 14/22 sem alvo de
  metadados (ver U1), e o interior do método aguardado é outro filho
  (ver U2). Sem `metadata_methods.jsonl` não há como provar que nenhum
  deles alcança código de jogo.
- **(b) Acionada por código de jogo ou só pelo harness de QA? — PARCIAL.**
  `ResetWorld()` é pública no handler do painel de QA; nenhum chamador
  aparece no arquivo do dono. O acionamento (botão do painel ou código
  de teste) não está estabelecido; ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? — PARCIAL.**
  Campos visíveis são UI do painel de QA + estado/builder/dono/
  awaiter. Mas o que o reset faz no mundo depende do interior de
  `ResetWorldAsync_Internal`, desconhecido aqui; ver U2.
- **(d) O motivo de exclusão bate com bytes + `.cs`? — SIM, como
  consistência.** Dono em `PWC.QA.RTA`, `ResetWorld` async void que
  esconde/mostra o painel de QA ao redor de um reset interno.
  Consistência não é prova; a exclusão está revista, não verificada.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, 95 instr., 22 calls) | `out/recon/t026-flow-census/020013e1.json` | `3daf435b…` |
| Bytes da janela + desassembly capstone | `out/recon/t026-flow-census/020013e1.bin` | `fe5d9ffc…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `.../RTA/RTAPanelUIHandler.cs` | `32bc7a75…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 22 | `batch-20-24/specs_batch-22.json` | (entrada do filho) |
| Base HEAD/revisão; .so presente em `il2cpp_in/` | `batch-20-24/BASE_NOTE.md` | — |

SHAs dos inputs externos: `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`, 200; 404 no caminho antigo `out/recon/il2cpp/`),
`global-metadata.dat` `1ea14cf5…` (404, confirmado),
`metadata_methods.jsonl` `7d6a73ce…` (404, confirmado).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade de 14 dos 22 alvos BL (bloqueador da prova de
  dependência oculta). Resolve com `metadata_methods.jsonl`.
- **U2** — o que `ResetWorldAsync_Internal` faz por dentro (o que
  "resetar o mundo" significa no jogo). É o filho irmão 020013e2
  deste mesmo lote; resolve com o veredito dele.
- **U3** — prova de acionamento: `ResetWorld()` pública, sem chamador
  visível no arquivo do dono. Resolve com resolução de call-sites.
- **U4 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U5** — comportamento completo de lifecycle (o que o reset faz,
  término/erro/cancelamento além dos ramos observados,
  SetStateMachine). Resolve com U1/U2 + janelas irmãs.
- **U6** — cinco `b` idênticos inalcançáveis entre as entradas de
  `throw` e o caminho de exceção (padding ou artefato; inalcançáveis
  de qualquer forma).
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar este filho

1. `metadata_methods.jsonl` (404 no main) para nomear os 14 alvos BL.
2. `global-metadata.dat` (404 no main) para tipos declarantes.
3. Veredito do filho irmão 020013e2 (`ResetWorldAsync_Internal`) e
   re-checagem deste registro contra ele.
4. Resolução de call-sites de `ResetWorld()` para provar o acionamento.
5. Reconciliação/aceite de T024 e T025 (e exame de T022/T023).
6. Revisão independente deste registro parcial antes de qualquer done.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz "404 on main"
   em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é de fato 404,
   mas o `.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so`
   (200 no main, commit d59ef7f3, SHA `b63661fa…`, conforme BASE_NOTE).
   Não muda o veredito: o `.so` sozinho não nomeia alvos BL nem o
   interior de `ResetWorldAsync_Internal` (isso exige os dois arquivos
   de metadados, ambos 404). O `.so` não foi baixado nesta rodada (sem
   jump table neste filho) e não foi usado.
2. **Ressalva de leitura do censo (não uma contradição)**:
   `method.body_status` é `UNKNOWN_not_recovered_by_inventory` embora
   o vaddr exista e a janela desmonte. O campo descreve o estado de
   recuperação do inventário, não a existência de bytes; a janela
   existe, é fixada por SHA e foi desmontada aqui de forma independente.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro revê a exclusão
  (parcial), não certifica lifecycle. A identificação do produtor da
  `Task` como método da mesma classe QA fortalece a consistência da
  exclusão, mas não prova que nada está escondido (U1/U2).
- O `file_offset` de MoveNext e dos 14 BL sem metadados usa o delta
  0x4000 medido nos 8 `metadata_targets` **do próprio filho**; os 14
  estão marcados como derivados, não fixados por metadados, no
  `result.json`.
- O arquivo `RTAPanelUIHandler.cs` serve também aos filhos 020013e2 e
  020013e3 deste lote (mesmo SHA); cada registro cita só a sua máquina.
