# Notas — T026/STATE_MACHINE/02000e82 (filho 20/20 do sub-lote 6)

Máquina: `<Start>d__1`, typedef 3712, token `0x02000e82`,
dono `Game.Home.HomeManager`. Base: main HEAD `9491571f`, fila revisão 1919 (per
assignment); registro do filho lido em `reports/recon/tasks.json` na main (rev 1919, SHA `860d3e96…`), verificado idêntico ao snapshot local rev 1918 (SHA `9a5a2c2f…`): estado `pending`, dependências `T022, T023, T024, T025`, 0
attempts, `lease=null`, `review=null`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. Primeiro contrato deste filho — não há contrato anterior a
reconciliar.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo
   (708 bytes, SHA `0a924d8ac6ff6bdc…`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA `e3f9b1dab520c909…`).
   Cruzamento com o censo: **177/177 endereços
   alcançáveis, 24/24 calls, 27/27
   taken edges idênticos** ao `census.json` (SHA
   `a0b2a0289d407b85…`). Janela
   `0x2057178..0x205743c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Instruções lineares fora do alcance do censo: 0
   (calls lineares extras: 0).
2. **Tabela de transições T0–T13**: T0/T1/T2/T11/T12/T13 são linhas explícitas de
   **não-medido** (só assinatura Cpp2IL — factory/ctor/Dispose/Current/Reset
   não têm `.bin` nesta rodada, ver U8); as demais vêm do desassembly:
- **T3** — dispatch: `cmp #2` → estado 2, `cmp #1` → estado 1, `cbnz` → `false` para qualquer outro estado; censo 177/177 endereços, 24/24 calls, 27/27 taken edges, ZERO extras lineares. Retorno carregado em `w20` (0/1).
- **T4 (estado 0)** — `ExitResetMode()`; `get_IsEditor()`: fora do editor → cauda completa na mesma chamada; editor + singleton nulo → `LoadScene(nome, Single)` + yield `null`, `state=1`; editor + singleton presente → cauda completa.
- **T5 (estado 1)** — `UnloadSceneAsync(nome)` + cauda completa na mesma chamada.
- **T6 (cauda, som)** — `IsPlaying(1001)`; tocando + nome == `_themeSoundName` → pula `Play`; senão `Play(tema, 1.0, 1.0, 1001, 1, 0, 0, null)`.
- **T7 (cauda, backup)** — `EnsureBackup()`.
- **T8 (cauda/estado 2)** — byte remoto (`+0x50`) limpo → yield `null`, `state=2`, `true`; setado → `ShouldShowWindow()` → `Show()` ou `false`. Estado 2 pula som e backup e só re-checa o byte.
- **T9/T10** — estado inválido → `false`; nulos → pad único `bl 0x1b88980` (U1). Singleton nulo no estado 0 NÃO vai ao pad: carrega a cena e yield `null` (T4).
3. **Cpp2IL** — `owner.cs` (1261 bytes, SHA `669784c2084efa82…`,
   re-verificado): d__1 class lines 6-25 (only 3 fields: <>1__state, <>2__current, <>4__this — NO display-class field); factory Start() lines 48-49; owner field _themeSoundName +0x20 (L44, string) — the only owner field in this owner.cs
   `get_Current` tem `Length: 8` no Cpp2IL — corpo nativo **não** medido,
   portanto sem SHA de corpo neste contrato.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 177 instr., 708 B, arestas, calls | `census.json` + `move-next.bin` | `a0b2a0289d407b85…` / `0a924d8ac6ff6bdc…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `e3f9b1dab520c909…` (capstone 5.0.7) |
| Campos, factory, getters Length 8 | `owner.cs` | `669784c2084efa82…` |
| Wrappers Start/Stop (externo) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `reports/recon/tasks.json` na main (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helper fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — helper `0x1b88980` (pad único compartilhado).
- **U2** — `Reset` não medido.
- **U4** — singleton/fonte de som, nome da cena, significado do `1001`, fonte de backup, identidade do byte remoto.
- **U3/U5/U6/U7/U8/U9/U11** — scheduler, regiões de exceção, helpers de runtime, `Dispose`, factory/ctor/`Current`/`Reset`, dependências T022–T025, cobertura global (ver `result.json`).
- Sem U10/U12: nenhum literal `.rodata` e nenhuma jump table neste filho.

## Divergências encontradas

Nenhuma — primeiro contrato deste filho; nada havia a reconciliar. O cruzamento censo == desassembly bateu em 177/177, 24/24 e 27/27, com zero instruções lineares extras — a janela inteira é verificada pelo censo. Observação: 12 das 24 calls têm alvo de metadados; as demais são helpers de runtime, alloc/barrier e o pad de nulo. Diferença estrutural: segunda máquina de TRÊS estados do sub-lote, com retorno em `w20` (não `w0` direto) e um estado 2 que só re-checa o byte remoto.

## Ressalvas para a revisão

- Factory/ctor/Dispose/Current/Reset **não foram medidos** nesta rodada —
  as linhas T0/T1/T2/T7/T8/T9 registram isso explicitamente em vez de
  importar SHAs de outros filhos (os corpos idênticos do piloto não foram
  assumidos aqui).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary`). Além disso, a certificação final depende de
  T024/T025 (U9).
- O done deste filho depende de revisão independente (fila:
  `attempts=[]`, `review=null`).
