# Notas — T026/STATE_MACHINE/020013dc (filho 1/5 do lote 22)

Máquina: `<StartTests>d__7`, typedef 5082, token `0x020013dc`,
dono `PWC.QA.RTA.RTAPanelLogsPageUI`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Veredito: PARTIAL.** A exclusão registrada é consistente com o que bytes
+ `.cs` mostram (painel de QA RTA, `StartTests` async void, só chamadas
mscorlib resolvidas), mas a prova de que nenhuma dependência exigida está
escondida **não fecha**: 17 dos 22 alvos BL não têm alvo de metadados e
não podem ser nomeados sem `metadata_methods.jsonl` (404 no main), e o
produtor da `Task` aguardada não é identificado. O filho segue pending.
Nenhum contrato semântico de lifecycle foi fabricado.

## O que foi medido (nesta rodada)

1. **Censo** — `out/recon/t026-flow-census/020013dc.json` (26.783 bytes,
   SHA `ae2fb714d9e2d1e8caa2fb75e05dd5c9c6160eb89145599c954be0aadf07582c`,
   verificado antes do uso; bate com a spec: 476 bytes, 115 instruções,
   `bounded_flow_only`): método MoveNext, `method_definition_index`
   28896, token `0x060070e1`, rid 28897, slot 4, flags 481,
   `generic_container_index` 4294967295, `implementation_flags` 0,
   `parameter_count` 0, vaddr igual ao início da janela de inspeção,
   `body_status: UNKNOWN_not_recovered_by_inventory` (ressalva de
   leitura do inventário, ver Divergências). Janela de inspeção até o
   próximo início de metadados, `capped: false`,
   `complete_body_proven: false`, `semantic_completion: false`,
   `can_accept_machine: false`.
2. **Bin + desassembly independente** — `out/recon/t026-flow-census/020013dc.bin`
   (476 bytes, SHA `b78f52030634b1b8f620937a9f13bf7d60542963465411535d0d3cae653732a7`,
   verificado contra `inspection.sha256` antes de desmontar). Desmontado
   com capstone 5.0.7 (ARM64 little-endian): 119 instruções lineares,
   das quais 115 são as alcançáveis do censo. Contagem estrita conferida
   por programa: 12 taken, 1 RET (nunca contado como taken), 22 BL,
   0 BLR. Todos os 12 sítios taken conferem com instruções reais de
   desvio no capstone, e os 22 sítios/alvos BL conferem com a lista
   `calls` do censo (a menos do prefixo `#` que o capstone imprime).
   As 4 instruções lineares fora do conjunto alcançável decodificam
   como `b` para o início do caminho de exceção e nenhum arco do censo
   as atinge (ver U6). O último BL da janela cai fora dela, no
   `exclusive_stop` (ver listagem).
3. **Chamadas resolvidas vs. não resolvidas** — 5 de 22 BL têm
   `metadata_targets`, todos mscorlib de maquinaria async
   (`Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`,
   `TaskAwaiter.GetResult`, `AsyncVoidMethodBuilder.SetResult`,
   `AsyncVoidMethodBuilder.SetException`). Delta `file_offset`:
   0x4000 em 5/5 (medido a partir dos `metadata_targets` do próprio
   filho). Os outros 17 BL não têm alvo de metadados e não foram
   nomeados. O `file_offset` de MoveNext é o vaddr menos 0x4000, e os
   `file_offset`s dos 17 BL sem metadados usam o mesmo delta do próprio
   filho, marcados como derivados (não fixados por metadados) no
   `result.json`.
4. **Fluxo observado (só o que os bytes mostram)** — prólogo com dois
   guardas de inicialização estática; despacho de estado no campo em
   offset 0x0 (`cbz` para o caminho de retomada quando o estado é 0);
   caminho de entrada com dois guardas sobre um campo em offset 0xe0 e
   busca da `Task` aguardada por duas indireções a partir de um campo
   estático; um único `await` (GetAwaiter / get_IsCompleted /
   GetResult); escritas de estado 0 (suspensão), -1 (retomada), -2
   (conclusão); epílogo único com um só RET; caminho de exceção com
   SetException ou cauda de re-lançamento. Os offsets de campo do
   `.cs` (0x0 estado, 0x8 builder, 0x28 awaiter) batem com o
   endereçamento nos bytes. Nenhuma tabela de estados semântica foi
   construída: o produtor da `Task` e 17 alvos são desconhecidos.
5. **`.cs` do dono — EXISTE e foi lido** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/RTA/RTAPanelLogsPageUI.cs`
   (1.405 bytes, 56 linhas, SHA
   `39984f1150ce8db60569f1969244ce4b890a061060614bf4f4c30ae229e827dc`):
   namespace `PWC.QA.RTA`; classe `RTAPanelLogsPageUI` herdando de
   `RTAPanelSettingsPageUI`; struct `[CompilerGenerated]`
   `<StartTests>d__7 : IAsyncStateMachine` (linhas 6–16) com campos
   `<>1__state` (int, 0x0), `<>t__builder`
   (AsyncVoidMethodBuilder, 0x8), `<>u__1` (TaskAwaiter, 0x28);
   `MoveNext()` vazio (linha 12); `SetStateMachine` com
   `[DebuggerHidden]` e vazio (linhas 14–15); campos do dono só de UI
   e caminhos de log (`_panel` GameObject, `_text` TMP_Text, `_scroll`
   ScrollRect, quatro `string` de caminho de log); `StartTests()` com
   `[AsyncStateMachine]` (linhas 52–53), corpo vazio no Cpp2IL;
   **nenhuma menção a `StartCoroutine` em todo o arquivo** (0
   ocorrências) — e nem faria sentido: é async void, não coroutine;
   **nenhum chamador de `StartTests` visível no arquivo**.
6. **`.cs` da classe base (apoio à checagem b)** —
   `RTAPanelSettingsPageUI.cs` (801 bytes, 32 linhas, SHA
   `6623241f6e87538c5f0d19fcf5d2c1a4f900e585100db2c44031cd8564cfb19f`,
   baixado do main; não está na spec do filho): classe abstrata
   herdando de `RTAMonoBehaviour`; campo `_startTestsButton`
   (Button, linha 12); função local `[CompilerGenerated]`
   `<ShowSetingsPage>g__OnStartTestsButtonPressed|7_0` (linha 17,
   grafia como na fonte); `StartTests()` abstrato (linha 27). A única
   cadeia de acionamento visível é UI do painel de QA (botão ->
   handler -> `StartTests` abstrato -> este override). Corpos vazios
   no Cpp2IL, então a chamada não é provada por bytes; nenhum chamador
   de código de jogo aparece em nenhum dos dois arquivos.
7. **Fila (rev 2210)** — registro do filho lido em `tasks_main.json`
   (SHA `c1c36dfa…`, igual à base verificada pelo coordenador): estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review
   dependencies." Lido apenas; não modificado.

## Listagem de desassembly (capstone 5.0.7, base no início da janela)

```
0x21ff098 stp x30, x21, [sp, #0x10]
0x21ff09c stp x20, x19, [sp, #0x20]
0x21ff0a0 adrp x20, #0x44fd000
0x21ff0a4 ldrb w8, [x20, #0x5b9]
0x21ff0a8 mov x19, x0
0x21ff0ac tbnz w8, #0, #0x21ff0d0
0x21ff0b0 adrp x0, #0x41d3000
0x21ff0b4 ldr x0, [x0, #0xa68]
0x21ff0b8 bl #0x1b886e8
0x21ff0bc adrp x0, #0x41c8000
0x21ff0c0 ldr x0, [x0, #0xd00]
0x21ff0c4 bl #0x1b886e8
0x21ff0c8 mov w8, #1
0x21ff0cc strb w8, [x20, #0x5b9]
0x21ff0d0 str xzr, [sp, #8]
0x21ff0d4 ldr w8, [x19]
0x21ff0d8 cbz w8, #0x21ff188
0x21ff0dc adrp x20, #0x41c8000
0x21ff0e0 ldr x20, [x20, #0xd00]
0x21ff0e4 ldr x0, [x20]
0x21ff0e8 ldr w8, [x0, #0xe0]
0x21ff0ec cbnz w8, #0x21ff0f4
0x21ff0f0 bl #0x1b8885c
0x21ff0f4 adrp x21, #0x44fd000
0x21ff0f8 ldrb w8, [x21, #0x5ed]
0x21ff0fc cbnz w8, #0x21ff114
0x21ff100 adrp x0, #0x41c8000
0x21ff104 ldr x0, [x0, #0xd00]
0x21ff108 bl #0x1b886e8
0x21ff10c mov w8, #1
0x21ff110 strb w8, [x21, #0x5ed]
0x21ff114 ldr x0, [x20]
0x21ff118 ldr w8, [x0, #0xe0]
0x21ff11c cbnz w8, #0x21ff128
0x21ff120 bl #0x1b8885c
0x21ff124 ldr x0, [x20]
0x21ff128 ldr x8, [x0, #0xb8]
0x21ff12c ldr x0, [x8, #0x30]
0x21ff130 cbz x0, #0x21ff1cc
0x21ff134 mov x1, xzr
0x21ff138 bl #0x33cbf2c
0x21ff13c str x0, [sp, #8]
0x21ff140 add x0, sp, #8
0x21ff144 mov x1, xzr
0x21ff148 bl #0x3283b04
0x21ff14c tbnz w0, #0, #0x21ff19c
0x21ff150 str wzr, [x19]
0x21ff154 ldr x8, [sp, #8]
0x21ff158 mov x0, x19
0x21ff15c str x8, [x0, #0x28]!
0x21ff160 mov x1, xzr
0x21ff164 bl #0x1b88694
0x21ff168 adrp x8, #0x41d3000
0x21ff16c ldr x8, [x8, #0xa68]
0x21ff170 add x0, x19, #8
0x21ff174 ldr x3, [x8]
0x21ff178 add x1, sp, #8
0x21ff17c mov x2, x19
0x21ff180 bl #0x24e1b70
0x21ff184 b #0x21ff1bc
0x21ff188 ldr x8, [x19, #0x28]
0x21ff18c mov w9, #-1
0x21ff190 str x8, [sp, #8]
0x21ff194 str xzr, [x19, #0x28]
0x21ff198 str w9, [x19]
0x21ff19c add x0, sp, #8
0x21ff1a0 mov x1, xzr
0x21ff1a4 bl #0x3283bd0
0x21ff1a8 mov w8, #-2
0x21ff1ac str w8, [x19], #8
0x21ff1b0 mov x0, x19
0x21ff1b4 mov x1, xzr
0x21ff1b8 bl #0x3284328
0x21ff1bc ldp x20, x19, [sp, #0x20]
0x21ff1c0 ldp x30, x21, [sp, #0x10]
0x21ff1c4 add sp, sp, #0x30
0x21ff1c8 ret 
0x21ff1cc bl #0x1b88980
0x21ff1d0 b #0x21ff1e4
0x21ff1d4 b #0x21ff1e4
0x21ff1d8 b #0x21ff1e4
0x21ff1dc b #0x21ff1e4
0x21ff1e0 b #0x21ff1e4
0x21ff1e4 mov x20, x0
0x21ff1e8 cmp w1, #1
0x21ff1ec b.ne #0x21ff264
0x21ff1f0 mov x0, x20
0x21ff1f4 bl #0x3f939e0
0x21ff1f8 mov x20, x0
0x21ff1fc adrp x0, #0x41ae000
0x21ff200 ldr x0, [x0, #0xd8]
0x21ff204 bl #0x1b886fc
0x21ff208 ldr x8, [x20]
0x21ff20c ldr x1, [x8]
0x21ff210 bl #0x1b88dac
0x21ff214 tbz w0, #0, #0x21ff23c
0x21ff218 ldr x20, [x20]
0x21ff21c bl #0x3f939f0
0x21ff220 mov w8, #-2
0x21ff224 str w8, [x19], #8
0x21ff228 mov x0, x19
0x21ff22c mov x1, x20
0x21ff230 mov x2, xzr
0x21ff234 bl #0x3284498
0x21ff238 b #0x21ff1bc
0x21ff23c mov w0, #8
0x21ff240 bl #0x3f93aa0
0x21ff244 ldr x8, [x20]
0x21ff248 str x8, [x0]
0x21ff24c adrp x1, #0x3f99000
0x21ff250 add x1, x1, #0xd88
0x21ff254 mov x2, xzr
0x21ff258 bl #0x3f93ab0
0x21ff25c mov x20, x0
0x21ff260 bl #0x3f939f0
0x21ff264 mov x0, x20
0x21ff268 bl #0x1c4d150
0x21ff26c bl #0x1914dc0
```

## A checagem central, item a item

- **(a) Callees alcançam código de jogo? — NÃO FECHA.** 5/22 resolvidos,
  todos mscorlib. 17/22 sem alvo de metadados (ver U1). O produtor da
  `Task` aguardada também não é identificado (ver U2). Sem
  `metadata_methods.jsonl` não há como provar que nenhum deles alcança
  código de jogo.
- **(b) Acionada por código de jogo ou só pelo harness de QA? — PARCIAL.**
  A única cadeia visível é QA (botão do painel RTA -> handler ->
  `StartTests`). Nenhum chamador de jogo visível. Mas corpos Cpp2IL
  vazios impedem prova por bytes; ver U3.
- **(c) Tipos/campos compartilhados com sistemas de jogo? — PARCIAL.**
  Campos visíveis são UI/caminhos de log + estado/builder/awaiter.
  O tipo do produtor da `Task` é desconhecido, então não dá para
  excluir compartilhamento; ver U2.
- **(d) O motivo de exclusão bate com bytes + `.cs`? — SIM, como
  consistência.** Dono em `PWC.QA.RTA`, `StartTests` async void numa
  página de logs do painel de QA, só maquinaria async resolvida.
  Consistência não é prova; a exclusão está revista, não verificada.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Censo verbatim (método, janela, 115 instr., 22 calls) | `out/recon/t026-flow-census/020013dc.json` | `ae2fb714…` |
| Bytes da janela + desassembly capstone | `out/recon/t026-flow-census/020013dc.bin` | `b78f5203…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine e de chamador | `.../RTA/RTAPanelLogsPageUI.cs` | `39984f11…` |
| Botão + handler + StartTests abstrato | `.../RTA/RTAPanelSettingsPageUI.cs` | `6623241f…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `batch-20-24/tasks_main.json` (rev 2210) | `c1c36dfa…` |
| Aceite do filho / escopo do lote 22 | `batch-20-24/specs_batch-22.json` | (entrada do filho) |
| Base HEAD/revisão; .so presente em `il2cpp_in/` | `batch-20-24/BASE_NOTE.md` | — |

SHAs dos inputs externos: `libil2cpp.so` `b63661fa…` (presente em
`il2cpp_in/`, 200; 404 no caminho antigo `out/recon/il2cpp/`),
`global-metadata.dat` `1ea14cf5…` (404, confirmado),
`metadata_methods.jsonl` `7d6a73ce…` (404, confirmado).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U7)

- **U1** — identidade de 17 dos 22 alvos BL (bloqueador da prova de
  dependência oculta). Resolve com `metadata_methods.jsonl`.
- **U2** — produtor da `Task` aguardada (campo estático + indireções
  em offsets 0xb8/0x30, sem alvo de metadados). Resolve com
  `global-metadata.dat` + `metadata_methods.jsonl`.
- **U3** — prova de acionamento: só a cadeia QA por nome; corpos Cpp2IL
  vazios. Resolve com resolução de call-sites de `StartTests`.
- **U4 — dependências T022/T023/T024/T025**: não examinadas nesta rodada;
  T024/T025 são blockers do aceite do pai.
- **U5** — comportamento completo de lifecycle (o que a `Task` faz,
  término/erro/cancelamento além dos ramos observados,
  SetStateMachine). Resolve com U1/U2 + janelas irmãs.
- **U6** — quatro `b` idênticos inalcançáveis entre o RET e o caminho
  de exceção (padding ou artefato; inalcançáveis de qualquer forma).
- **U7** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas.

## O que falta para fechar este filho

1. `metadata_methods.jsonl` (404 no main) para nomear os 17 alvos BL.
2. `global-metadata.dat` (404 no main) para identificar o produtor da
   `Task` aguardada (campo estático e campos em 0xb8/0x30).
3. Resolução de call-sites de `StartTests` para provar o acionamento.
4. Reconciliação/aceite de T024 e T025 (e exame de T022/T023).
5. Revisão independente deste registro parcial antes de qualquer done.

## Divergências encontradas

1. **Spec desatualizada sobre `libil2cpp.so`**: a spec diz "404 on main"
   em `out/recon/il2cpp/libil2cpp.so`. O caminho antigo é de fato 404,
   mas o `.so` ESTÁ versionado no repo em `il2cpp_in/libil2cpp.so`
   (200 no main, commit d59ef7f3, SHA `b63661fa…`, conforme BASE_NOTE).
   Não muda o veredito: o `.so` sozinho não nomeia alvos BL nem o
   produtor da `Task` (isso exige os dois arquivos de metadados, ambos
   404). O `.so` não foi baixado nesta rodada (sem jump table neste
   filho) e não foi usado.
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
  (parcial), não certifica lifecycle. Tratar a consistência observada
  como prova de que nada está escondido contradiz a evidência registrada
  (U1/U2).
- O `file_offset` de MoveNext e dos 17 BL sem metadados usa o delta
  0x4000 medido nos 5 `metadata_targets` **do próprio filho**; os 17
  estão marcados como derivados, não fixados por metadados, no
  `result.json`.
