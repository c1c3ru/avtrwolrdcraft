# Notas — T026/STATE_MACHINE/02000402 (sub-lote 17 do lote 4, T026)

Máquina: `<InvisibleCheck>d__23`, typedef 1024, token `0x02000402`,
dono `PazuCore.AF.Library.LibraryTextureComponent`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (160 bytes, SHA `c61daaf3d55f2976576c48a409a40d8918916976a9b2e38a6667249eafa8432b`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **40/40 endereços alcançáveis, 4/4 calls, arestas taken idênticas (9/9, strict; RET separado, 1/1)** ao `census.json` (SHA `07d7d6ac4eb75821510d18be6596c7461863325bd0bfe7c246c4c5a6cdff70cb`). Janela `0x1d14d9c..0x1d14e3c`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d14da4`, `cmp #1` → estado 1 (`0x1d14de0`), `cbnz -> 0x1d14e28` (qualquer outro estado, incluindo -1, → `false`). Sem guarda lazy-init, sem adrp/GOT nesta janela.

   - Estado 0 (`0x1d14dbc`): `state=-1`; `cbz this -> 0x1d14e38` (sumidouro); `String.IsNullOrEmpty(_textureName +0x50)` em `0x1d14dd0`; nome nulo/vazio → `false` (conclui SEM `ReleaseTexture`); senão `loopsCounter=0` e yield.

   - Estado 1 (`0x1d14de0`): `state=-1`; `loopsCounter+=1`, `cmp #2`; `< 2` → yield; `>= 2` → `ReleaseTexture` (`0x1d143b8`) e `false`.

   - Yield (`0x1d14e00`): `Current = _invisbileCheckWaitInterval (+0x58)` via `str` pré-indexado em `0x1d14e04` + write barrier em `0x1d14e0c`; `state=1` via `stur [x19,#-8]` em `0x1d14e14`; `return true`. Total de yields antes da conclusão: exatamente 2 (estado 0 e estado 1 com contador 1), salvo nome nulo/vazio (0 yields).

   - Sumidouro: 3 `cbz` → `BL 0x1b88980` em `0x1d14e38` (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/factory: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__23`, owner.cs line 19 (4 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<loopsCounter>5__2` +0x28), factory `InvisibleCheck` com `[IteratorStateMachine]`, owner.cs lines 85-86; `ReleaseTexture`, owner.cs line 102; `_textureName` +0x50, owner.cs line 68; `_invisbileCheckWaitInterval` +0x58, owner.cs line 69; `INVISIBLE_CHECK_INTERVAL = 1`, owner.cs line 57 (ligação com o WaitForSeconds não medida, U10).

4. **Fila (rev 2124, cópia local verificada)** — registro do filho em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 40 instr. (censo), 160 B, arestas, 4 calls (censo) | `census.json` + `census.bin` | `07d7d6ac…` / `c61daaf3…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `fd47f46b…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `77cd9068…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, main HEAD 91983211) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-17.json` | `e7329342…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos 3 caminhos this-null.
- **U2** — Nenhum call sem metadados nesta janela; o desconhecido limita-se aos helpers (U6) e aos corpos dos callees (U4).
- **U3** — Semântica do scheduler Unity (`yield return WaitForSeconds`, StartCoroutine) — sem duração medida; retomada, pausa/timescale, destruição do host e StopCoroutine não observados.
- **U4** — Corpos dos callees gerenciados (String.IsNullOrEmpty, ReleaseTexture).
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos da máquina.
- **U6** — Internos dos helpers: 0x1b88694 (write barrier), 0x1b88980 (null sink).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui.
- **U8** — Estrutura interna de factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; como a coroutine é iniciada (call site de StartCoroutine, comportamento host-null).
- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada.
- **U10** — Identidades estáticas e constantes: se `INVISIBLE_CHECK_INTERVAL = 1` é a duração do `_invisbileCheckWaitInterval`, e o que o limite 2 do loopsCounter denota.
- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, main HEAD `91983211`).
