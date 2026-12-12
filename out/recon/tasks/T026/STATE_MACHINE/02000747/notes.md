# Notas — T026/STATE_MACHINE/02000747 (sub-lote 2 do lote 1)

Máquina: `<StartCounting>d__12`, typedef 1861, token `0x02000747`,
dono `Game.Level.LevelHologramProjectorHandler`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (2.140 bytes, SHA `b66e999a…`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (535 instruções decodificadas). Cruzamento com o censo **na cobertura do censo**: **76/76 endereços alcançáveis, 13/13 calls, 3/3 taken edges idênticos** ao `flow-census/02000747.json` (SHA `c32e4a7a…`). Janela `0x1de5c88..0x1de64e4`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **D1 — divergência de cobertura do censo (não de conteúdo)**: o censo cobre só prólogo + despacho + epílogo (76 instruções em 3 trechos). O despacho é por **jump table** (`br x10` em `0x1de5d88`, tabela uint16 em `0xb559c2`, base dos handlers `0x1de5d8c`), que o extrator de fluxo não segue. Os 9 handlers (`0x1de5d8c..0x1de631c`, 357 instruções, 56 BLs) foram decodificados do `.bin` nesta rodada e são medição própria, não confirmação do censo. 459 instruções / 79 BLs são os totais de todo o código fora do censo (535−76 instruções, 92−13 BLs): handlers 357/56, blocos de saída compartilhados 58/10 fora das corridas do censo, 5 BLs de stubs e tail 39/8.
3. **Tabela de transições T0–T15**: H0 (som de contagem + `i=0`, entra no loop), H1 (`i++`, volta ao loop head), loop head (mostra `_countdownSprites[i]`, espera literal `0xb30018`, sai quando `i >= len-2` para o bloco de 0,5s → estado 3), H2 (LeanTween + espera 0,5s → 5), H3 (loop condicional sobre struct em stack + delayed calls → mostra último sprite + espera literal `0xb30054` → 4), H4 (espera 1,5s → 8), H5 (LeanTween com literal `0xb2fdc4` → 2), H6 (último sprite + espera literal `0xb30110` → 6), H7 (LeanTween + 0,5s → 7), H8 (método do dono `0x1de5b3c` + `false`). Cada handler põe `state=-1` antes de qualquer chamada.
4. **Mapeamento estado→handler NÃO provado**: os bytes da tabela em `0xb559c2` não estão no `.bin` — H0/H1/H8 são atribuídos por restrição de comportamento (não por prova). Os valores dos 4 literais de espera (`0xb30018`, `0xb30054`, `0xb30110`, `0xb2fdc4`) também não estão na evidência (U5). Onze chamadas nos handlers não têm nome resolvido (U4).
5. **Cpp2IL** — `LevelHologramProjectorHandler.cs` (2.587 bytes, SHA `b43151d8…`, re-verificado): classe `d__12` nas linhas 17–52 (4 campos: `<>1__state +0x10`, `<>2__current +0x18`, `<>4__this +0x20`, `<i>5__2 +0x28`), factory `StartCounting` nas linhas 84–85, `_countdownSprites +0x40` (linha 65), `_TweenID +0x68` (linha 72), `_countSoundName +0x48` (linha 67), `_soundPlayer +0x50` (linha 69).
6. **Código após o `ret`**: a janela continua até `0x1de64e4` com dez stubs `b #0x1de6470` e um bloco que chama `0x3f939e0/0x3f939f0/0x29c0b1c/0x1c4d150/0x1b88978/0x1914dc0` — inalcançável a partir da entrada do MoveNext, registrado em T15 como fora do recorte (provavelmente o corpo do próximo método).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 76 instr., 2140 B, arestas, 13 calls | `batch-01/sub-batch-2/02000747/flow-census.json` + `.bin` | `c32e4a7a…` / `b66e999a…` |
| Desassembly MoveNext (esta rodada) | `batch-01/sub-batch-2/02000747/move-next.asm.txt` | `8510661f…` (capstone 5.0.7) |
| Classe/campos/métodos Cpp2IL | `batch-01/sub-batch-2/evidence/diffablecs/Assembly-CSharp/Game/Level/LevelHologramProjectorHandler.cs` | `b43151d8…` |
| Estado pending, deps T022–T025 | `t026_proposed_tasks.json` (spec do filho, lote 2) | `60d8cd7a…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `in_repo_inputs` da spec
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — exact semantics on the null-guard paths (does it throw, which exception, does it return).
- **U2** — Internal structure and bodies of the factory, .ctor, Dispose, both get_Current getters and Reset — including whether Dispose is a no-op, what Current returns outside yields, and whether Reset throws.
- **U3** — Unity scheduler semantics of the yields and of starting/stopping this coroutine — resumption order, pause/timescale, host destruction and StopCoroutine dispatch unobserved.
- **U4** — State->handler mapping for states 0..8 — which handler runs for each state — and therefore the full state graph and the termination path. Also the identities of the unresolved callees in the handlers (0x3caed9c, 0x288170
- **U5** — The VALUES of the four literal wait durations (loop head, H3 exit, H6, H5/tween s2).
- **U6** — Helper 0x1b8885c — exact semantics of the guarded generic/type call (does it initialize a generic instantiation, throw, or return).
- **U7** — Helper initialization/allocation/write-barrier internals (0x1b88694 write barrier, 0x1b886e8 lazy class init, 0x1b88970 allocation).
- **U8** — Helper 0x1b88988 — exact semantics on the index-out-of-range paths (does it throw IndexOutOfRangeException, which message, does it return).
- **U9** — Full exception regions and complete method bodies.
- **U10** — Dependency unknowns T022, T023, T024, T025 — the final lifecycle certification of this machine depends on them, and this delimited work does NOT wait for their completion. T024 is unreconciled (parent acceptance blocker,
- **U11** — Global async/event/coroutine coverage — this contract covers exactly one machine; no claim about the other 448 T026 children, the 458 events or the 1147 closure candidates.

## Divergências encontradas

- **D1** — The census covers only the prologue + dispatch + epilogue (76 instructions in 3 contiguous runs: 0x1de5c88..0x1de5d88, 0x1de6324..0x1de6328, 0x1de6410..0x1de6430). The 9 jump-table handlers in 0x1de5d8c..0x1de631c (357 instructions, 56 BLs) are NOT in the census reachable set because the census does not follow the computed branch (br x10 at 0x1de5d88). 459 instructions / 79 BLs are the totals for ALL non-census code (535-76 instructions, 92-13 BLs): handlers 357/56, shared exit blocks 58/10 outside the census runs (0x1de6320..0x1de6410, less the 3 census-covered instructions at 0x1de6324, 0x1de6328, 0x1de6410), 5 stub BLs (0x1de6434..0x1de6444), tail 39/8 (0x1de6448..0x1de64e0). The handlers were decoded from the verified .bin in this run; the census cross-check for this child is therefore 76/76 addresses, 13/13 calls, 3/3 taken edges ON THE CENSUS COVERAGE ONLY — the handler calls are this run's own measurement, not census-confirmed.

## Ressalvas para a revisão

- Este contrato é o **primeiro** para este filho (não há contrato anterior para
  reconciliar). As janelas de factory/ctor/Dispose/Current/Reset **não** foram medidas
  nesta rodada (ver U2): nenhuma afirmação sobre elas foi feita — nem mesmo que
  Dispose seja um no-op.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). A certificação final depende de
  T024/T025 (U-DEP).
- O done deste filho depende de revisão independente.
