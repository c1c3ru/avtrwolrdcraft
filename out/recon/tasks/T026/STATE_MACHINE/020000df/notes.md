# Notas — T026/STATE_MACHINE/020000df (filho 4/5 do lote 20)

Máquina: `<Start>d__4`, typedef 221, token `0x020000df`, dono
`LobbyHelloWorld`. Base: fila revisão 2210, main HEAD `5b583264`,
filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: `accept_exclusion_record`.** Este registro revê a exclusão
registrada contra bytes medidos e o `.cs` do dono, e registra a prova
limitada (bounded) de que nenhuma dependência exigida se esconde atrás
da exclusão. **Não é um contrato de lifecycle**: nenhum estado,
transição, yield, término/erro/cancelamento ou fronteira temporal é
certificado. O aceite do pai para certificação de lifecycle NÃO está
atendido por este registro — e não é alegado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/020000df.json`
   (45.051 bytes, SHA `b38a2d82f02c2a0747c03fa532ea4a5c9c4373c4396bd62172049422e9834ad7`,
   confere exatamente com a spec; o campo `bytes: 824` da spec é o
   `inspection.bytes`, não o tamanho do arquivo JSON — ver D2):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, 187 instruções alcançáveis, 41 calls,
   202 instruction edges, `unknown_control: 0`,
   `exception_edges_recovered: false`, `complete_body_proven: false`.
   Método MoveNext: `method_definition_index` 1975, token `0x060007b8`,
   rid 1976, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x20f0ce8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x20f0ce8`, exclusive stop `0x20f1020`, 824 bytes, SHA
   `4d48f7378423cca70d9ed0d3e68d62aea3cb14a1be223c675199a5211363e332`,
   `next_metadata_start` `0x20f1020`, `capped: false`.
2. **`.bin` do censo** — `out/recon/t026-flow-census/020000df.bin`
   (824 bytes, SHA `4d48f737…`, confere com `inspection.sha256`).
   Re-desmontado de forma independente com capstone 5.0.7 (AArch64 LE):
   206 instruções na janela; 187 batem com o censo; 19 fora do
   conjunto alcançável, em 2 blocos: `0x20f0ec0–0x20f0ee4` (10 instr:
   5× `b #0x20f0ee8` + 5× `b #0x20f0f90`) e `0x20f0f74–0x20f0f94`
   (9 instr: landing-pad com 3× `b #0x20f0f90`, 4 mov, 1 BL para
   `0x3f939f0` em `0x20f0f84`, 1× `b #0x20f0f98`). O BL em `0x20f0f84`
   também está FORA da lista de calls do censo. Contagem strict no
   conjunto alcançável: 23 branches (tbnz 1, cbz 5, b.ne 3, b 8,
   tbz 4, cbnz 2) e RET separado: exatamente 1, em `0x20f0ea8` — RET
   nunca contado como taken. Nenhum branch indireto. Dispatch de
   estado: `tbnz` em `0x20f0d00` para `0x20f0d30` (primeiro branch da
   janela, após load de flag de init de classe).
3. **Calls — todos re-verificados** — os 41 call sites do censo
   foram confirmados pelo capstone (41 BL + 0 BLR, sites e alvos
   idênticos; todo BL desmontado no conjunto alcançável está na lista
   do censo). Alvos nomeados por metadados (9): `ExecuteLobbyDemoAsync`
   (site `0x20f0d80`) e `CleanupDemoLobbyAsync` (site `0x20f0db8`) —
   os dois métodos-irmãos do demo, Assembly-CSharp — mais
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`/`GetResult`,
   `AsyncVoidMethodBuilder.SetResult`/`SetException` (mscorlib),
   `Debug.Log` e `Debug.LogException` (UnityEngine). Nenhum namespace
   PWC, nenhum tipo de jogo Assembly-CSharp. **Isto fecha a cadeia do
   demo por medição direta**: `Start` aguarda `ExecuteLobbyDemoAsync`
   e depois `CleanupDemoLobbyAsync`. Os demais sites sem metadados:
   helpers il2cpp (`0x1b88980` ×4, `0x1b886e8` ×3, `0x1b886fc` ×3,
   `0x1b8885c` ×2, `0x1b88694` ×2, `0x1b88dac` ×2), stubs PLT
   (`0x3f939e0` ×2, `0x3f939f0` ×3, `0x3f93aa0` ×2, `0x3f93ab0` ×2),
   helpers de landing-pad (`0x1c4d150`, `0x1914dc0` — caracterizados
   no filho 020000dc) e 1 alvo gerenciado sem nome chamado 2 vezes
   (`0x24e0d70`, ver item 4).
4. **Alvo sem nome sondado** — `0x24e0d70` (sites `0x20f0e60` e
   `0x20f0e98`, no corpo principal, antes do RET): sonda
   somente-leitura no `.so` do repo (128 B, `probe_24e0d70.bin`):
   prólogo de contexto genérico (`sub sp, #0x90`; frame str/stp;
   `ldr [x3,#0x38]`), mesma família de `0x24d0d70` (filho 020000dc)
   e `0x24cffe0`/`0x24d0dec` (filho 020000dd). Diferente daqueles, é
   chamado a partir do corpo principal, não só do tail de exceção
   (ver U1).
5. **`.cs` do dono — MESMO arquivo dos filhos 1–3** —
   `LobbyHelloWorld.cs` (2.701 bytes, 88 linhas, SHA `b2d245fa…`,
   re-verificado): máquina `<Start>d__4` (linhas 51–62). Campos com
   offsets recuperados: `<>1__state` int 0x0, `<>t__builder`
   AsyncVoidMethodBuilder 0x8, `<>4__this` LobbyHelloWorld 0x28,
   `<>u__1` TaskAwaiter 0x30. `MoveNext()` (linha 59) vazio;
   `SetStateMachine` (linha 62) com `[DebuggerHidden]`, vazio.
   Funções de início idênticas às dos filhos 1–3. Nenhum
   `StartCoroutine` no arquivo. **Esta máquina É o `Start()`** —
   método de lifecycle Unity (`async void`).
6. **file_offset** — delta `0x4000` re-derivado dos
   `metadata_targets` DO PRÓPRIO filho: 9/9 alvos distintos
   (vaddr − file_offset = `0x4000`). MoveNext vaddr `0x20f0ce8` →
   file_offset `0x20ecce8`. Em `calls[]`, alvos com metadados usam o
   `file_offset` verbatim do censo; alvos sem metadados usam
   alvo − `0x4000` marcados `derived_delta_0x4000_not_metadata_pinned`;
   sem BLR neste filho.
7. **Fila (rev 2210)** — registro do filho em `tasks_main.json`
   (SHA `c1c36dfa…`): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason` idêntico ao dos filhos 1–3. Lido apenas; não
   modificado (verificado no filho 020000dc).
8. **Censo global** — `inputs/t026_flow_census.json`: a entrada de
   `0x020000df` bate exatamente com o arquivo do slot (mesmo SHA,
   824 bytes, 187 instruções, `bounded_flow_only`, `capped: false`).

## A checagem central (dependência requerida oculta)

- (a) Callees alcançam código de jogo? **Não identificado.** 9 alvos
  nomeados: 2 métodos-irmãos do demo + mscorlib + UnityEngine.
  Restante caracterizado (helpers runtime, wrapper genérico, stubs
  PLT, infra de landing-pad compartilhada). Nenhum alvo PWC.
- (b) Acionada por código de jogo ou só pelo harness/QA? **Pelo
  lifecycle Unity.** Esta máquina É o `Start()` — o engine a
  aciona; ela por sua vez chama os dois métodos-irmãos do demo
  (BLs nomeados medidos).
- (c) Tipos/campos compartilhados com sistemas de jogo? **Não.**
  Só `<>4__this`, builder void, awaiter. Dono só com campos de demo
  + tipo SDK `Lobby`.
- (d) O motivo registrado bate com bytes + `.cs`? **Sim** — `Start`
  do demo de lobby, exclusão de lobby registrada.

A prova é limitada (bounded) ao que foi medido; a lacuna residual de
nomes está em U1–U3, explícita para a revisão independente.

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (mesma dos filhos
  1–3: 404 no caminho antigo; o arquivo está em `il2cpp_in/libil2cpp.so`).
- **D2** — `bytes: 824` da spec é `inspection.bytes`, não o tamanho
  do JSON do censo (45.051 bytes). Sem contradição.
- **D3** — dois blocos de stubs (19 instruções) presentes no `.bin`
  mas fora do conjunto alcançável do censo, com `unknown_control: 0`;
  o BL em `0x20f0f84` também está fora da lista de calls do censo
  (ver U4).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — identidade de `0x24e0d70` (wrapper de contexto genérico,
  chamado 2 vezes no corpo principal). Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — alvos finais dos 4 stubs PLT (mesmos do filho 1).
- **U3** — `0x1c4d150` (sem nome) e `0x1914dc0` (não desmonta).
- **U4** — propósito dos dois blocos de stubs e por que o censo os
  exclui (e o BL em `0x20f0f84`) do conjunto alcançável e da lista
  de calls.
- **U5 — dependências T022/T023/T024/T025**: todas `pending`.
- **U6** — todo o comportamento de lifecycle (não certificado).
- **U7** — entrada/factory/ctor (função de início sozinha não certifica).
- **U8** — fronteira lobby/demo.
- **U9** — cobertura global (1 de 449 máquinas).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente** — o done
  depende dela.
- O aceite do pai **não** está atendido por este registro: ele revê a
  exclusão, não certifica lifecycle.
- Pontos que mais merecem o olhar do revisor: U1 (`0x24e0d70`
  chamado no corpo principal, não só no tail — o alvo sem nome de
  maior peso neste filho), a prova limitada em
  `scope_exclusion_reviewed`, e a divergência D3. Se o revisor
  entender que só a nomeação fecha a checagem (a), o veredito cai
  para partial e o filho segue pending.
