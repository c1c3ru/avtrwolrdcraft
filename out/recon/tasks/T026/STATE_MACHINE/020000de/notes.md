# Notas — T026/STATE_MACHINE/020000de (filho 3/5 do lote 20)

Máquina: `<GetPlayerFromAnonymousLoginAsync>d__7`, typedef 220, token
`0x020000de`, dono `LobbyHelloWorld`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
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

1. **Censo do slot** — `out/recon/t026-flow-census/020000de.json`
   (78.828 bytes, SHA `ffa2658b191b277020b911ba381f47d149afbe4fe67b7d13abae892ae904dc0e`,
   confere exatamente com a spec; o campo `bytes: 1488` da spec é o
   `inspection.bytes`, não o tamanho do arquivo JSON — ver D2):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, 355 instruções alcançáveis, 67 calls,
   388 instruction edges, `unknown_control: 0`,
   `exception_edges_recovered: false`, `complete_body_proven: false`.
   Método MoveNext: `method_definition_index` 1973, token `0x060007b6`,
   rid 1974, slot 4, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x20f069c`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x20f069c`, exclusive stop `0x20f0c6c`, 1488 bytes, SHA
   `398d055f85470c4c889f6a0431a84e58363f8cedff5353ec8492955e41812799`,
   `next_metadata_start` `0x20f0c6c`, `capped: false`.
2. **`.bin` do censo** — `out/recon/t026-flow-census/020000de.bin`
   (1488 bytes, SHA `398d055f…`, confere com `inspection.sha256`).
   Re-desmontado de forma independente com capstone 5.0.7 (AArch64 LE):
   372 instruções na janela; 355 batem com o censo; 17 fora do
   conjunto alcançável — um único bloco `0x20f0b78–0x20f0bb8` (17×
   `b #0x20f0bbc`, mesmo padrão do bloco de 22 do filho 020000dc).
   Contagem strict no conjunto alcançável: 42 branches
   (tbnz 2, cbz 12, b.eq 5, b.ne 6, b 9, cbnz 5, tbz 3) e RET
   separado: exatamente 1, em `0x20f0ac8` — RET nunca contado como
   taken. Nenhum branch indireto. Dispatch de estado: `tbnz` em
   `0x20f06b8` para `0x20f073c` (primeiro branch da janela, após load
   de flag de init de classe).
3. **Calls — todos re-verificados** — os 67 call sites do censo
   foram confirmados pelo capstone (62 BL + 5 BLR, sites e alvos
   idênticos; todo BL/BLR desmontado na janela está na lista do
   censo). Alvos nomeados por metadados (8): `AuthenticationService.get_Instance`
   (Unity.Services.Authentication, 5 sites), `Player..ctor`
   (Unity.Services.Lobbies.Models), `String.Concat`,
   `Task.GetAwaiter`, `TaskAwaiter.get_IsCompleted`/`GetResult`,
   `InvalidOperationException..ctor` (mscorlib), `Debug.Log`
   (UnityEngine). Nenhum namespace PWC, nenhum tipo de jogo
   Assembly-CSharp. Notável: **nenhum** `AsyncTaskMethodBuilder.SetResult`/
   `SetException` nomeado aqui — a máquina retorna `Task<Player>` e
   usa `AsyncTaskMethodBuilder<Player>`; os correspondentes genéricos
   estão entre os alvos sem nome (ver item 4). Os demais sites sem
   metadados: helpers il2cpp (`0x1b886e8` ×10, `0x1b88980` ×6,
   `0x1b886fc` ×6, `0x1b7ba44` ×5, `0x1b8885c` ×5, `0x1b88970` ×3,
   `0x1b8884c` ×1, `0x1b88dac` ×1, `0x1b88694` ×1), stubs PLT e
   helpers de landing-pad (`0x3f939e0`, `0x3f939f0`, `0x3f93aa0`,
   `0x3f93ab0`, `0x1c4d150`, `0x1914dc0` — caracterizados no filho
   020000dc).
4. **Alvos sem nome sondados** — 4 alvos sondados somente-leitura no
   `.so` do repo (128 B cada, `probe_*.bin`):
   - `0x307bb90` (site `0x20f0ab4`, imediatamente antes do RET) e
     `0x307bdc0` (site `0x20f0c30`, tail de exceção): gêmeos quase
     idênticos — prólogo str/stp, `adrp` para a página `0x44ff000`,
     `ldrb` de bytes de flag estática adjacentes (`0xfa4` / `0xfa5`).
     **Observação de posicionamento apenas, não um nome:** um no
     caminho de conclusão e o outro no tail de exceção casa com um
     par SetResult/SetException de `AsyncTaskMethodBuilder<Player>` —
     mas isso NÃO é prova e nenhum nome é alegado (ver U1).
   - `0x23fe074` (site `0x20f0b0c`, tail de exceção): prólogo de
     contexto genérico (`ldr [x3,#0x38]`, mesma família de `0x24d0d70`
     do filho 020000dc).
   - `0x28f8fa8` (site `0x20f0a4c`): stub de generic-sharing, já
     sondado no filho 020000dd.
   - `0x1b8884c` (site `0x20f0b68`): helper (`stp xzr,xzr,[x0,#0x38]`;
     `bl 0x1b48ee0`; `b 0x1ba609c`); o piloto (U2 de 02000278) o
     identificou como helper do caminho de exceção do Reset.
5. **`.cs` do dono — MESMO arquivo dos filhos 1–2** —
   `LobbyHelloWorld.cs` (2.701 bytes, 88 linhas, SHA `b2d245fa…`,
   re-verificado): máquina `<GetPlayerFromAnonymousLoginAsync>d__7`
   (linhas 38–49). Campos com offsets recuperados: `<>1__state` int
   0x0, `<>t__builder` AsyncTaskMethodBuilder<Player> 0x8, `<>u__1`
   TaskAwaiter 0x20. Sem campo `<>4__this` (o método é estático).
   `MoveNext()` (linha 46) vazio; `SetStateMachine` (linha 49) com
   `[DebuggerHidden]`, vazio. Funções de início idênticas às dos
   filhos 1–2. Nenhum `StartCoroutine` no arquivo.
6. **Gatilho medido entre filhos** — a máquina-irmã
   `ExecuteLobbyDemoAsync` chama a função de início desta máquina:
   BL nomeado no filho 020000dd (site `0x20ed624`) para vaddr
   `0x20ec990` (`LobbyHelloWorld.GetPlayerFromAnonymousLoginAsync`,
   token `0x060007b0`). Cadeia do demo: `Start` →
   `ExecuteLobbyDemoAsync` → `GetPlayerFromAnonymousLoginAsync` →
   `CleanupDemoLobbyAsync`, toda dentro do dono excluído.
7. **file_offset** — delta `0x4000` re-derivado dos
   `metadata_targets` DO PRÓPRIO filho: 8/8 alvos distintos
   (vaddr − file_offset = `0x4000`). MoveNext vaddr `0x20f069c` →
   file_offset `0x20ec69c`. Em `calls[]`, alvos com metadados usam o
   `file_offset` verbatim do censo; alvos sem metadados usam
   alvo − `0x4000` marcados `derived_delta_0x4000_not_metadata_pinned`;
   BLR (alvo nulo) tem file_offset nulo.
8. **Fila (rev 2210)** — registro do filho em `tasks_main.json`
   (SHA `c1c36dfa…`): estado `pending`, dependências
   `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`,
   `scope.reason` idêntico ao dos filhos 1–2. Lido apenas; não
   modificado (verificado no filho 020000dc).
9. **Censo global** — `inputs/t026_flow_census.json`: a entrada de
   `0x020000de` bate exatamente com o arquivo do slot (mesmo SHA,
   1488 bytes, 355 instruções, `bounded_flow_only`, `capped: false`).

## A checagem central (dependência requerida oculta)

- (a) Callees alcançam código de jogo? **Não identificado.** 8 alvos
  nomeados: SDKs Unity Services + mscorlib + UnityEngine.Debug.
  Restante caracterizado (helpers runtime, wrappers genéricos, stubs
  PLT, infra de landing-pad compartilhada). Nenhum alvo PWC.
- (b) Acionada por código de jogo ou só pelo harness/QA? **Pela
  cadeia do demo** (`ExecuteLobbyDemoAsync` → esta máquina, medido
  no filho 020000dd), não por código de jogo.
- (c) Tipos/campos compartilhados com sistemas de jogo? **Não.**
  Só builder genérico de `Player` (SDK) + awaiter; método estático
  sem `<>4__this`. Dono só com campos de demo + tipo SDK `Lobby`.
- (d) O motivo registrado bate com bytes + `.cs`? **Sim** — helper
  de login anônimo do demo de lobby, exclusão de lobby registrada.

A prova é limitada (bounded) ao que foi medido; a lacuna residual de
nomes está em U1–U3, explícita para a revisão independente.

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (mesma dos filhos
  1–2: 404 no caminho antigo; o arquivo está em `il2cpp_in/libil2cpp.so`).
- **D2** — `bytes: 1488` da spec é `inspection.bytes`, não o tamanho
  do JSON do censo (78.828 bytes). Sem contradição.
- **D3** — bloco de 17× `b #0x20f0bbc` (`0x20f0b78–0x20f0bb8`)
  presente no `.bin` mas fora do conjunto alcançável do censo, com
  `unknown_control: 0` — não explicado pelo censo (ver U4).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — identidade de `0x307bb90`/`0x307bdc0` (gêmeos nos caminhos
  de conclusão/exceção; posicionamento casa com SetResult/SetException
  de `AsyncTaskMethodBuilder<Player>`, sem prova). Resolve com
  `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — identidade de `0x23fe074` e `0x28f8fa8` (wrappers genéricos).
- **U3** — stubs PLT, `0x1c4d150` e `0x1914dc0` (mesmos do filho 1).
- **U4** — propósito do bloco de 17 branches idênticos e por que o
  censo o exclui do conjunto alcançável.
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
- Pontos que mais merecem o olhar do revisor: a observação de
  posicionamento de U1 (gêmeos SetResult/SetException — hipótese,
  não nome), a prova limitada em `scope_exclusion_reviewed`, e a
  divergência D3. Se o revisor entender que só a nomeação fecha a
  checagem (a), o veredito cai para partial e o filho segue pending.
