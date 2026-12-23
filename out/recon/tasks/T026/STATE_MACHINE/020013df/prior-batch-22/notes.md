# Notas — T026/STATE_MACHINE/020013df (filho 2/5 do lote 22)

Máquina: `<StartTests>d__0`, typedef 5085, token `0x020013df`,
dono `PWC.QA.RTA.RTAPanelStoreSettingsPageUI`. Base: fila revisão 2210,
main HEAD `5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A exclusão registrada é consistente com o que bytes
+ `.cs` mostram — e aqui a evidência é mais forte que no filho anterior:
a `Task` aguardada é produzida por `PWC.QA.RTA.RTAManager.StartTestsAsync`,
e as demais chamadas resolvidas são só Unity/mscorlib. Mesmo assim a
prova de que nenhuma dependência exigida está escondida **não fecha**:
27 dos 36 alvos BL não têm alvo de metadados e não podem ser nomeados
sem `metadata_methods.jsonl` (404 no main), incluindo a chamada cujo
retorno é passado como argumento para `StartTestsAsync`. O filho segue
pending. Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013df.json` (41.762 bytes,
   SHA `2fcbabcd286551bae7916fad6bbbef4d56a2c74dc8e37d3e2942dad1022ecb63`,
   verificado antes do uso; bate com a spec: 776 bytes, 182 instruções,
   `bounded_flow_only`): método MoveNext, `method_definition_index`
   28910, token `0x060070ef`, rid 28911, slot 4, flags 481,
   `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, vaddr igual ao início da janela de inspeção,
   `body_status: UNKNOWN_not_recovered_by_inventory` (ressalva de
   leitura do inventário, ver Divergências). Janela de inspeção até o
   próximo início de metadados, `capped: false`,
   `complete_body_proven: false`, `semantic_completion: false`,
   `can_accept_machine: false`. Ressalva: a lista `calls` do censo não
   está ordenada por sítio (os BL em dois endereços da faixa de
   `throw` aparecem depois do último BL da janela); ordenação apenas —
   as 36 entradas foram conferidas uma a uma contra o capstone.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013df.bin`
   (776 bytes, SHA `179a5992854e3572cb771e728f0e7c3551c939ca241bfe24cbe69c0f1db28c8f`,
   verificado contra `inspection.sha256` antes de desmontar). Desmontado
   com capstone 5.0.7 (ARM64 little-endian): 194 instruções lineares,
   das quais 182 são as alcançáveis do censo. Contagem estrita conferida
   por programa: 15 taken, 1 RET (nunca contado como taken), 36 BL,
   0 BLR. Todos os 15 sítios taken conferem com instruções reais de
   desvio no capstone, e os 36 sítios/alvos BL conferem com a lista
   `calls` do censo. As 12 instruções lineares fora do conjunto
   alcançável decodificam como `b` para o início do caminho de exceção
   e nenhum arco do censo as atinge (ver U6). O último BL da janela cai
   fora dela, no `exclusive_stop` (ver listagem).
3. **Chamadas resolvidas vs. não resolvidas** — 9 de 36 BL têm
   `metadata_targets`: `System.String.Format`,
   `UnityEngine.Component.get_gameObject`, `UnityEngine.Debug.Log`,
   `PWC.QA.RTA.RTAManager.StartTestsAsync`,
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`,
   `TaskAwaiter.GetResult`, `AsyncVoidMethodBuilder.SetResult`,
   `AsyncVoidMethodBuilder.SetException`. Delta `file_offset`:
   0x4000 em 9/9 (medido a partir dos `metadata_targets` do próprio
   filho). Os outros 27 BL não têm alvo de metadados e não foram
   nomeados — entre eles a chamada que calcula o argumento passado a
   `StartTestsAsync` e o par de chamadas que alimenta o `String.Format`.
   O `file_offset` de MoveNext é o vaddr menos 0x4000, e os
   `file_offset`s dos 27 BL sem metadados usam o mesmo delta do próprio
   filho, marcados como derivados (não fixados por metadados) no
   `result.json`.
4. **Fluxo observado (só o que os bytes mostram)** — prólogo com seis
   guardas de inicialização estática; despacho de estado no campo em
   offset 0x0 (`cbz` para o caminho de retomada quando o estado é 0);
   caminho de entrada: lê o dono (`<>4__this`, offset 0x28), formata
   uma mensagem de log a partir dos índices de início/fim (offsets
   0x50/0x54), chama `get_gameObject` + `Debug.Log`; busca um objeto
   gerenciador por campo estático e duas indireções; calcula
   fim − início e chama o alvo não resolvido que produz o argumento;
   chama `RTAManager.StartTestsAsync` e aguarda a `Task` devolvida
   (um único `await`: GetAwaiter / get_IsCompleted / GetResult);
   escritas de estado 0 (suspensão), -1 (retomada), -2 (conclusão);
   epílogo único com um só RET; caminho de exceção com SetException
   ou cauda de re-lançamento. Os offsets de campo do `.cs` (0x0 estado,
   0x8 builder, 0x28 dono, 0x30 awaiter) e da classe base (0x50/0x54
   índices) batem com o endereçamento nos bytes. Nenhuma tabela de
   estados semântica foi construída: 27 alvos e o interior de
   `StartTestsAsync` são desconhecidos.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelStoreSettingsPageUI.cs`
   (785 bytes, 31 linhas, SHA
   `29b6d07729dcd4ea7c61cedd9ba3917c611c11e25083a4ef78acdacb86c89eda`):
   namespace `PWC.QA.RTA`; classe `RTAPanelStoreSettingsPageUI`
   herdando de `RTAPanelIndexesSettingsPageUI`; struct
   `[CompilerGenerated]` `<StartTests>d__0 : IAsyncStateMachine`
   (linhas 6–17) com campos `<>1__state` (int, 0x0), `<>t__builder`
   (AsyncVoidMethodBuilder, 0x8), `<>4__this`
   (RTAPanelStoreSettingsPageUI, 0x28), `<>u__1` (TaskAwaiter, 0x30);
   `MoveNext()` vazio (linha 13); `SetStateMachine` com
   `[DebuggerHidden]` e vazio (linhas 15–16); `StartTests()` com
   `[AsyncStateMachine]` (linhas 27–28), corpo vazio no Cpp2IL;
   **nenhuma menção a `StartCoroutine`** — e nem faria sentido: é
   async void, não coroutine; **nenhum chamador de `StartTests`
   visível no arquivo**.
6. **`.cs` das classes base (apoio às checagens b/c)** —
   `RTAPanelIndexesSettingsPageUI.cs` (948 bytes, 32 linhas, SHA
   `56987ee228e62a83875005442daf5c247c7d1e8434765542d0e1cab0bf4715d1`):
   herda de `RTAPanelSettingsPageUI` (linha 3); campos
   `_startIndexInputField` (0x40), `_endIndexInputField` (0x48),
   `_currentStartIndex` (int, 0x50, linha 9), `_currentEndIndex`
   (int, 0x54, linha 10) — os dois inteiros que o desassembly lê e
   formata no log. `RTAPanelSettingsPageUI.cs` (801 bytes, 32 linhas,
   SHA `6623241f6e87538c5f0d19fcf5d2c1a4f900e585100db2c44031cd8564cfb19f`,
   mesmo arquivo já lido para o filho 020013dc, mesmo SHA): campo
   `_startTestsButton` (Button, linha 12), função local
   `<ShowSetingsPage>g__OnStartTestsButtonPressed|7_0` (linha 17,
   grafia como na fonte), `StartTests()` abstrato (linha 27). A única
   cadeia de acionamento visível é UI do painel de QA (botão ->
   handler -> `StartTests` abstrato -> este override). Corpos vazios
   no Cpp2IL, então a chamada não é provada por bytes; nenhum chamador
   de código de jogo aparece em nenhum dos três arquivos.
7. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`
   (SHA `c1c36dfa…`, igual à base verificada pelo coordenador): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.

## Listagem de desassembly (capstone 5.0.7, base no início da janela)

```
0x21ff540 str x30, [sp, #0x10]
0x21ff544 stp x22, x21, [sp, #0x20]
0x21ff548 stp x20, x19, [sp, #0x30]
0x21ff54c adrp x20, #0x44fd000
0x21ff550 ldrb w8, [x20, #0x5c0]
0x21ff554 mov x19, x0
0x21ff558 tbnz w8, #0, #0x21ff5ac
0x21ff55c adrp x0, #0x41d3000
0x21ff560 ldr x0, [x0, #0xa88]
0x21ff564 bl #0x1b886e8
0x21ff568 adrp x0, #0x41ac000
0x21ff56c ldr x0, [x0, #0xae8]
0x21ff570 bl #0x1b886e8
0x21ff574 adrp x0, #0x41ad000
0x21ff578 ldr x0, [x0, #0xb78]
0x21ff57c bl #0x1b886e8
0x21ff580 adrp x0, #0x41d3000
0x21ff584 ldr x0, [x0, #0xa90]
0x21ff588 bl #0x1b886e8
0x21ff58c adrp x0, #0x41d3000
0x21ff590 ldr x0, [x0, #0x950]
0x21ff594 bl #0x1b886e8
0x21ff598 adrp x0, #0x41d3000
0x21ff59c ldr x0, [x0, #0xa98]
0x21ff5a0 bl #0x1b886e8
0x21ff5a4 mov w8, #1
0x21ff5a8 strb w8, [x20, #0x5c0]
0x21ff5ac str xzr, [sp, #0x18]
0x21ff5b0 ldr w8, [x19]
0x21ff5b4 cbz w8, #0x21ff730
0x21ff5b8 ldr x20, [x19, #0x28]
0x21ff5bc cbz x20, #0x21ff778
0x21ff5c0 adrp x22, #0x41ad000
0x21ff5c4 ldr x22, [x22, #0xb78]
0x21ff5c8 ldr w8, [x20, #0x50]
0x21ff5cc ldr x0, [x22]
0x21ff5d0 str w8, [sp, #0xc]
0x21ff5d4 add x1, sp, #0xc
0x21ff5d8 bl #0x1b88864
0x21ff5dc mov x21, x0
0x21ff5e0 ldr w8, [x20, #0x54]
0x21ff5e4 ldr x0, [x22]
0x21ff5e8 str w8, [sp, #8]
0x21ff5ec add x1, sp, #8
0x21ff5f0 bl #0x1b88864
0x21ff5f4 adrp x8, #0x41d3000
0x21ff5f8 ldr x8, [x8, #0xa98]
0x21ff5fc mov x2, x0
0x21ff600 ldr x0, [x8]
0x21ff604 mov x1, x21
0x21ff608 mov x3, xzr
0x21ff60c bl #0x31e040c
0x21ff610 mov x21, x0
0x21ff614 mov x0, x20
0x21ff618 mov x1, xzr
0x21ff61c bl #0x3cc84e4
0x21ff620 adrp x8, #0x41ac000
0x21ff624 ldr x8, [x8, #0xae8]
0x21ff628 mov x22, x0
0x21ff62c ldr x0, [x8]
0x21ff630 ldr w8, [x0, #0xe0]
0x21ff634 cbnz w8, #0x21ff63c
0x21ff638 bl #0x1b8885c
0x21ff63c mov x0, x21
0x21ff640 mov x1, x22
0x21ff644 mov x2, xzr
0x21ff648 bl #0x3ca5680
0x21ff64c adrp x21, #0x41d3000
0x21ff650 ldr x21, [x21, #0x950]
0x21ff654 ldr x0, [x21]
0x21ff658 ldr w8, [x0, #0xe0]
0x21ff65c cbnz w8, #0x21ff664
0x21ff660 bl #0x1b8885c
0x21ff664 adrp x22, #0x44fd000
0x21ff668 ldrb w8, [x22, #0x5ec]
0x21ff66c cbnz w8, #0x21ff684
0x21ff670 adrp x0, #0x41d3000
0x21ff674 ldr x0, [x0, #0x950]
0x21ff678 bl #0x1b886e8
0x21ff67c mov w8, #1
0x21ff680 strb w8, [x22, #0x5ec]
0x21ff684 ldr x0, [x21]
0x21ff688 ldr w8, [x0, #0xe0]
0x21ff68c cbnz w8, #0x21ff698
0x21ff690 bl #0x1b8885c
0x21ff694 ldr x0, [x21]
0x21ff698 ldr x8, [x0, #0xb8]
0x21ff69c ldr x0, [x8, #0x28]
0x21ff6a0 cbz x0, #0x21ff77c
0x21ff6a4 adrp x8, #0x41d3000
0x21ff6a8 ldr x8, [x8, #0xa90]
0x21ff6ac ldp w1, w9, [x20, #0x50]
0x21ff6b0 ldr x3, [x8]
0x21ff6b4 sub w2, w9, w1
0x21ff6b8 bl #0x2c558d0
0x21ff6bc mov x2, x0
0x21ff6c0 mov w0, #1
0x21ff6c4 mov w4, #1
0x21ff6c8 mov w1, wzr
0x21ff6cc mov x3, xzr
0x21ff6d0 mov x5, xzr
0x21ff6d4 bl #0x22221b4
0x21ff6d8 cbz x0, #0x21ff780
0x21ff6dc mov x1, xzr
0x21ff6e0 bl #0x33cbf2c
0x21ff6e4 str x0, [sp, #0x18]
0x21ff6e8 add x0, sp, #0x18
0x21ff6ec mov x1, xzr
0x21ff6f0 bl #0x3283b04
0x21ff6f4 tbnz w0, #0, #0x21ff744
0x21ff6f8 str wzr, [x19]
0x21ff6fc ldr x8, [sp, #0x18]
0x21ff700 mov x0, x19
0x21ff704 str x8, [x0, #0x30]!
0x21ff708 mov x1, xzr
0x21ff70c bl #0x1b88694
0x21ff710 adrp x8, #0x41d3000
0x21ff714 ldr x8, [x8, #0xa88]
0x21ff718 add x0, x19, #8
0x21ff71c ldr x3, [x8]
0x21ff720 add x1, sp, #0x18
0x21ff724 mov x2, x19
0x21ff728 bl #0x24e1dc0
0x21ff72c b #0x21ff764
0x21ff730 ldr x8, [x19, #0x30]
0x21ff734 mov w9, #-1
0x21ff738 str x8, [sp, #0x18]
0x21ff73c str xzr, [x19, #0x30]
0x21ff740 str w9, [x19]
0x21ff744 add x0, sp, #0x18
0x21ff748 mov x1, xzr
0x21ff74c bl #0x3283bd0
0x21ff750 mov w8, #-2
0x21ff754 str w8, [x19], #8
0x21ff758 mov x0, x19
0x21ff75c mov x1, xzr
0x21ff760 bl #0x3284328
0x21ff764 ldp x20, x19, [sp, #0x30]
0x21ff768 ldp x22, x21, [sp, #0x20]
0x21ff76c ldr x30, [sp, #0x10]
0x21ff770 add sp, sp, #0x40
0x21ff774 ret 
0x21ff778 bl #0x1b88980
0x21ff77c bl #0x1b88980
0x21ff780 bl #0x1b88980
0x21ff784 b #0x21ff7b8
0x21ff788 b #0x21ff7b8
0x21ff78c b #0x21ff7b8
0x21ff790 b #0x21ff7b8
0x21ff794 b #0x21ff7b8
0x21ff798 b #0x21ff7b8
0x21ff79c b #0x21ff7b8
0x21ff7a0 b #0x21ff7b8
0x21ff7a4 b #0x21ff7b8
0x21ff7a8 b #0x21ff7b8
0x21ff7ac b #0x21ff7b8
0x21ff7b0 b #0x21ff7b8
0x21ff7b4 b #0x21ff7b8
0x21ff7b8 mov x20, x0
0x21ff7bc cmp w1, #1
0x21ff7c0 b.ne #0x21ff838
0x21ff7c4 mov x0, x20
0x21ff7c8 bl #0x3f939e0
0x21ff7cc mov x20, x0
0x21ff7d0 adrp x0, #0x41ae000
0x21ff7d4 ldr x0, [x0, #0xd8]
0x21ff7d8 bl #0x1b886fc
0x21ff7dc ldr x8, [x20]
0x21ff7e0 ldr x1, [x8]
0x21ff7e4 bl #0x1b88dac
0x21ff7e8 tbz w0, #0, #0x21ff810
0x21ff7ec ldr x20, [x20]
0x21ff7f0 bl #0x3f939f0
0x21ff7f4 mov w8, #-2
0x21ff7f8 str w8, [x19], #8
0x21ff7fc mov x0, x19
0x21ff800 mov x1, x20
0x21ff804 mov x2, xzr
0x21ff808 bl #0x3284498
0x21ff80c b #0x21ff764
0x21ff810 mov w0, #8
0x21ff814 bl #0x3f93aa0
0x21ff818 ldr x8, [x20]
0x21ff81c str x8, [x0]
0x21ff820 adrp x1, #0x3f99000
0x21ff824 add x1, x1, #0xd88
0x21ff828 mov x2, xzr
0x21ff82c bl #0x3f93ab0
0x21ff830 mov x20, x0
0x21ff834 bl #0x3f939f0
0x21ff838 mov x0, x20
0x21ff83c bl #0x1c4d150
0x21ff840 bl #0x1914dc0
```

## A checagem central, item a item

- **(a) Callees alcançam código de jogo? — NÃO FECHA.** 9/36 resolvidos,
  todos QA/Unity/mscorlib, nenhum de jogo — incluindo o produtor da
  `Task` (`RTAManager.StartTestsAsync`, namespace `PWC.QA.RTA`).
  Mas 27/36 sem alvo de metadados (ver U1), e a chamada não resolvida
  mais relevante calcula o argumento passado a `StartTestsAsync`.
  Sem `metadata_methods.jsonl` não há como provar que nenhum deles
  alcança código de jogo.
- **(b) Acionada por código de jogo ou só pelo harness de QA? — PARCIAL.**
  A única cadeia visível é QA (botão do painel RTA -> handler ->
  `StartTests`, via as duas classes base). Nenhum chamador de jogo
  visível. Mas corpos Cpp2IL vazios impedem prova por bytes; ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? — PARCIAL.**
  Campos visíveis são UI/índices de teste + estado/builder/dono/
  awaiter. O tipo de retorno da chamada não resolvida e o interior de
  `StartTestsAsync` são desconhecidos, então não dá para excluir
  compartilhamento; ver U2.
- **(d) O motivo de exclusão bate com bytes + `.cs`? — SIM, como
  consistência.** Dono em `PWC.QA.RTA`, `StartTests` async void numa
  página de configurações do painel de QA, `Task` aguardada vinda de
  `RTAManager.StartTestsAsync`. Consistência não é prova; a exclusão
  está revista, não verificada.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, 182 instr., 36 calls) | `out/recon/t026-flow-census/020013df.json` | `2fcbabcd…` |
| Bytes da janela + desassembly capstone | `out/recon/t026-flow-census/020013df.bin` | `179a5992…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `.../RTA/RTAPanelStoreSettingsPageUI.cs` | `29b6d077…` |
| Índices 0x50/0x54; herança da base | `.../RTA/RTAPanelIndexesSettingsPageUI.cs` | `56987ee2…` |
| Botão + handler + StartTests abstrato | `.../RTA/RTAPanelSettingsPageUI.cs` | `6623241f…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 22 | `batch-20-24/specs_batch-22.json` | (entrada do filho) |
| Base HEAD/revisão; .so presente em `il2cpp_in/` | `batch-20-24/BASE_NOTE.md` | — |

SHAs dos inputs externos: `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`, 200; 404 no caminho antigo `out/recon/il2cpp/`),
`global-metadata.dat` `1ea14cf5…` (404, confirmado),
`metadata_methods.jsonl` `7d6a73ce…` (404, confirmado).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade de 27 dos 36 alvos BL (bloqueador da prova de
  dependência oculta). Resolve com `metadata_methods.jsonl`.
- **U2** — o que a chamada não resolvida calcula e o que
  `RTAManager.StartTestsAsync` faz por dentro (quais testes roda, o
  que toca no jogo). Resolve com `metadata_methods.jsonl` + censo/
  desassembly do próprio `StartTestsAsync`.
- **U3** — prova de acionamento: só a cadeia QA por nome; corpos Cpp2IL
  vazios. Resolve com resolução de call-sites de `StartTests`.
- **U4 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U5** — comportamento completo de lifecycle (o que a execução de
  testes faz, término/erro/cancelamento além dos ramos observados,
  SetStateMachine). Resolve com U1/U2 + janelas irmãs.
- **U6** — doze `b` idênticos inalcançáveis entre as entradas de
  `throw` e o caminho de exceção (padding ou artefato; inalcançáveis
  de qualquer forma).
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar este filho

1. `metadata_methods.jsonl` (404 no main) para nomear os 27 alvos BL.
2. `global-metadata.dat` (404 no main) para tipos declarantes e o
   interior de `StartTestsAsync`.
3. Censo/desassembly de `RTAManager.StartTestsAsync` (o que a `Task`
   aguardada executa).
4. Resolução de call-sites de `StartTests` para provar o acionamento.
5. Reconciliação/aceite de T024 e T025 (e exame de T022/T023).
6. Revisão independente deste registro parcial antes de qualquer done.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz "404 on main"
   em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é de fato 404,
   mas o `.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so`
   (200 no main, commit d59ef7f3, SHA `b63661fa…`, conforme BASE_NOTE).
   Não muda o veredito: o `.so` sozinho não nomeia alvos BL nem o
   interior de `StartTestsAsync` (isso exige os dois arquivos de
   metadados, ambos 404). O `.so` não foi baixado nesta rodada (sem
   jump table neste filho) e não foi usado. Uma tentativa de leitura
   por faixa via HTTP direto falhou no TLS do sandbox (erro de
   ferramenta, não evidência); não foi perseguida, porque o uso
   somente-leitura do `.so` nesta tarefa cobre jump tables — e este
   filho não tem nenhuma (`unknown_control: []`) — e nomear um alvo
   não fecharia a prova de 27 alvos.
2. **Ressalva de leitura do censo (não uma contradição)**:
   `method.body_status` é `UNKNOWN_not_recovered_by_inventory` embora
   o vaddr exista e a janela desmonte. O campo descreve o estado de
   recuperação do inventário, não a existência de bytes; a janela
   existe, é fixada por SHA e foi desmontada aqui de forma independente.
3. **Ordem da lista `calls` do censo**: dois BL da faixa de `throw`
   aparecem depois do último BL da janela. Só ordenação; as 36 entradas
   foram conferidas por sítio e alvo contra o capstone.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido: este registro revê a exclusão
  (parcial), não certifica lifecycle. A identificação do produtor da
  `Task` como `RTAManager.StartTestsAsync` fortalece a consistência da
  exclusão, mas não prova que nada está escondido (U1/U2).
- O `file_offset` de MoveNext e dos 27 BL sem metadados usa o delta
  0x4000 medido nos 9 `metadata_targets` **do próprio filho**; os 27
  estão marcados como derivados, não fixados por metadados, no
  `result.json`.
