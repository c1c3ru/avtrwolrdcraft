# Notas — T026/STATE_MACHINE/02000698 (sub-lote 10 do lote 2, T026)

Máquina: `<OnWeatherChangeCoroutine>d__13`, typedef 1686, token `0x02000698`,
dono `Game.World.LevelWeatherInteractionHandler`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **SHAs verificados antes do uso** — `census.json` `b2092848…` == spec
   (`evidence.flow_census.sha256`); `census.bin` `f80796f5…` == censo;
   `owner.cs` `fd5eb3c9…`; `move-next.asm.txt` `6227e72a…`. Filho confirmado
   `pending` na rev 2087 (`batch-02/tasks-main.json`).

2. **Desassembly independente de MoveNext** — o `.bin` do censo (416 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado: **104 instruções**
   (`0x1db485c..0x1db49fc`), idêntico ao `move-next.asm.txt` (104/104 linhas;
   só whitespace no `ret`). Cruzamento com o censo: **69/69 endereços e 6/6
   calls do censo presentes**; o desassembly encontra **35 instruções e 3 calls
   a mais** — as regiões de despacho das duas jump tables, inalcançáveis para o
   censo por causa dos dois `BR` indiretos (`0x1db48d0`, `0x1db4970`). `calls[]`
   e o crosscheck foram **reescritos contra o desassembly: 9 calls**, não 6.

3. **Tabela de transições T0–T6**:

   - Despacho: `ldr state` em `0x1db4894`, `cmp #1` → estado 1 (`0x1db4924`),
     `cbnz -> 0x1db49e8` (qualquer outro estado → `false`, T4).
   - Estado 0 (`0x1db48a8`): `state=-1` em `0x1db48b0` (str w9,[x19,#0x10]; `0x1db48ac` é mov w9,#-1) **antes** de qualquer
     evento; switch em `weatherType` (+0x20) via jump table em `0xb5596e`
     (mapeamento desconhecido, U1). O único bloco de case (`0x1db48d4`) carrega
     `_onSnowEndEvent` (+0x48) e o invoca via `0x3cda874` se não-nulo; nulo
     pula para o yield. **Estado 0 só pode disparar `_onSnowEndEvent` ou nada.**
     Yield: `WaitForSeconds(2.5f)` novo (`fmov s0,#2.5` em `0x1db48f8` — duração
     medida), `Current = wait`, `state = 1`, `return true`.
   - Estado 1 (`0x1db4924`): `state=-1`; valor chaveado lido de objeto via GOT
     `slot GOT 0x41ad410 -> [x0,#0xb8] -> [x8]` (identidade desconhecida, U2; o load `[x0,#0xe0]` em `0x1db4938` é guarda, não o valor chaveado); switch via
     jump table em `0xb55965` (mapeamento desconhecido, U1), 7 blocos de 16
     bytes a partir de `0x1db4974`: B0 SnowEnd (+0x40) termina; B1 ClearEnd
     (+0x28), B2 RainEnd (+0x38), B3 HalloweenEnd (+0x58) sempre re-disparam o
     yield; B4 ClearStart (+0x20) e B5 RainStart (+0x30) sempre terminam
     (não-nulo invoca via `0x1db49e0`/`0x1db49e4` e cai em `return false`; nulo vai direto ao epílogo); B6 HalloweenEnd (+0x58) termina.
     Cada re-yield (T3) aloca um `WaitForSeconds(2.5f)` novo, `state = 1`.
   - Término (T2): bloco terminal ou valor > 8 → `return false`, `state` fica
     -1, `Current` nunca limpo. Estado 0 não tem caminho direto de `false`
     (exceto o sumidouro de nulo, T5).
   - Sumidouro de nulo: 8 `cbz x20` convergem para `BL 0x1b88980` em `0x1db49f8`
     (última instrução da janela); efeito desconhecido (U3).
   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** (só stubs no .cs,
     linhas 26, 31, 34, 37, 40).

4. **Cpp2IL** — `owner.cs` (2226 bytes): classe `d__13` nas linhas 6–42 (4 campos);
   8 campos `UnityEvent` do handler nas linhas 45–59; factory
   `OnWeatherChangeCoroutine` nas linhas 71–72 com `[IteratorStateMachine]`.

## Divergências encontradas

- **Censo incompleto vs desassembly**: 69 instruções alcançáveis no censo contra
  104 no desassembly (35 a mais nas regiões de despacho); 6 calls no censo
  contra 9 no desassembly (`0x1db48e4`, `0x1db49e4` invoke, `0x1db49f8` sink).
  Limitação do censo (`bounded_flow_only`, `complete_body_proven=false`), não
  contradição: todo endereço/call/aresta do censo está no desassembly.
- **Formatação do .asm**: só whitespace no `ret` (`0x1db49f4`); conteúdo idêntico,
  arquivo não reescrito.

## Candidato a pending — motivo (U1)

O núcleo semântico desta máquina — qual valor de `WeatherType` dispara qual
`UnityEvent`, e quais valores do estado 1 re-disparam o yield vs terminam —
depende de **18 bytes de jump table em `libil2cpp.so`** (`0xb55965` e
`0xb5596e`), fora do repo e fora do `.bin` do censo. O contrato certifica o
conjunto limitado de efeitos e toda a estrutura em nível de instrução, mas NÃO
o mapeamento valor→evento. **Revisão independente decide done vs pending; não
marcar done só com este contrato.**

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Jump tables `0xb55965`/`0xb5596e`: mapeamento valor→bloco de case
  desconhecido; resolve com `libil2cpp.so`. → candidato a pending.
- **U2** — Identidade do valor chaveado no estado 1 (slot GOT `0x41ad410`,
  `[x0,#0xb8] -> [x8]`; guarda `[x0,#0xe0]` em `0x1db4938`); presume-se clima atual, não certificado.
- **U3** — Helper `0x1b88980` (sumidouro de nulo): semântica desconhecida.
- **U4** — Helper `0x1b8885c` (guarda na leitura do estado 1): semântica desconhecida.
- **U5** — Alvo `0x3cda874` (invoke de evento): identidade não certificada, sem
  alvo de metadados no censo.
- **U6** — Helpers `0x1b886e8`/`0x1b88970`/`0x1b88694` (init/alocação/write barrier).
- **U7** — Semântica do scheduler Unity (tempo escalado, retomada, stop, destruição).
- **U8** — Factory, `.ctor`, `Dispose`, `get_Current`, `Reset` não medidos; estado 0
  presumido, não medido.
- **U9** — Regiões de exceção não recuperadas; comportamento após throw desconhecido.
- **U10** — Dependências `T022/T023/T024/T025`.
- **U11** — `complete_body_proven=false`; fall-through após `BL 0x1b88980` sai da janela.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 104 instr., 416 B, 9 calls | `census.json` + `census.bin` | `b2092848…` / `f80796f5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` (regenerado, capstone 5.0.7) | `6227e72a…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `fd5eb3c9…` |
| Estado pending, deps T022–T025 | `batch-02/tasks-main.json` (rev 2087) | lido, não modificado |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` (batch 10) | verificado |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Gate de aceite do pai

Gate de aceite do pai: 449 filhos, 1 ready; bloqueios T024, T025, child-acceptance, universe, events-callbacks, semantic-gaps; `can_close_t026=false`.
