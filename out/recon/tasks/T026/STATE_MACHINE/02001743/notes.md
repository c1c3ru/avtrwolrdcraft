# Notas — T026/STATE_MACHINE/02001743 (filho 2/9 do sub-lote 9)

Máquina: `<AutoToggleBackCoroutine>d__12`, typedef 5953, token `0x02001743`,
dono `PWC.Level.LevelSpineAnimationOnClick`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA `7dc3ede4eca30417cf47e07b6c6918292ab38550b78a116f0f1bee224893dd1a`
     (confere com a spec; 11.267 bytes).
   - `movenext.bin` — SHA `86902bd57e3b5f7f86916cb51c07895403b4b6567fa477e211b07ca9fa40125a`
     (confere com o `inspection.sha256` do census; 184 bytes).
   - `owner.cs` (`PWC/Level/LevelSpineAnimationOnClick.cs`) — SHA
     `5487e548ce0b62c848eebd0cb2ed7ae4104ad987bc9ef0a8a6feda7b06a6309f`
     (2.635 bytes).
2. **Desassembly independente de MoveNext** — o `.bin` (184 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `69ddbc58365911620763d7d2d5a8a71095100124dfcf9f929b75354ff07cffb3`).
   Cruzamento com o censo: **46/46 endereços alcançáveis, 6/6 calls,
   6/6 taken edges idênticos** ao `census.json`. Janela
   `0x232b65c..0x232b714`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo + guarda lazy-init: flag em `0x44fe18b`; se unset, um BL
     `0x1b886e8` (GOT slot `0xf80` — o mesmo slot usado como type pointer do
     `WaitForSeconds` no estado 0).
   - Despacho: `state` em `0x232b68c`, `cmp #1`, `b.eq 0x232b6ec` (estado 1),
     `cbnz -> 0x232b6fc` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x232b6a4`; `<>4__this` nulo → helper
     `0x1b88980` (`0x232b710`); duração lida de `this+0x2c` em `s8`
     (`0x232b6b0`) — `this+0x2c` é `_autoToggleBackDuration` (owner.cs linha
     43, float, offset `0x2C`); alocação (`0x1b88970`, `0x232b6bc`),
     `mov v0.16b,v8.16b` (`0x232b6c0`, duração para `s0` — `d8` é
     callee-saved através do BL), `WaitForSeconds..ctor` (`0x3cd11cc`,
     `0x232b6cc`); `Current = wait` (`0x232b6d0`, write barrier `0x232b6dc`),
     `state = 1` (`0x232b6e4`), `return true`. Único yield do grafo.
   - Estado 1: `state=-1` em `0x232b6f0`; `<>4__this` nulo → helper
     `0x1b88980`; senão `SetIdleAnimation()` (`0x232b438`, `0x232b6f8`),
     `return false`. Sem segundo yield.
   - Nenhum clamp, comparação ou checagem de float na duração: valores
     negativos, zero, NaN ou `+Infinity` chegam ao `.ctor` sem alteração.
   - Sem delegates no MoveNext (nenhum `BLR` na janela).
4. **Cpp2IL** — `LevelSpineAnimationOnClick.cs` (2.635 bytes, SHA
   `5487e548…`, re-verificado): classe `d__12` nas linhas 6–41 (3 campos,
   linhas 8–10: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20);
   `get_Current` com `Length: 8` nas linhas 15 e 21;
   `AutoToggleBackCoroutine()` com
   `[IteratorStateMachine(typeof(<AutoToggleBackCoroutine>d__12))]` nas
   linhas 63–64; `_autoToggleBackDuration` float, offset `0x2C`, linha 43.
5. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`): identidades
   do wrapper StartCoroutine/StopCoroutine citadas só como externos; o
   chamador que inicia esta coroutine não foi recuperado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 46 instr., 184 B, arestas, 6 calls | `census.json` + `movenext.bin` | `7dc3ede4…` / `86902bd5…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `69ddbc58…` (capstone 5.0.7) |
| 3 campos, offsets, factory + `[IteratorStateMachine]`, `_autoToggleBackDuration` 0x2C | `owner.cs` | `5487e548…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (46 instr., 184 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `3eb4c173…` (medido nesta rodada; o notes do piloto cita o SHA pré-fix-up `f90b96c3…`) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado do piloto

Este filho **não tem contrato prévio de produtor**. Nada foi carregado
verbatim de outro filho: factory/ctor/Dispose/get_Current/Reset constam só
como declarações Cpp2IL, com `vaddr`/`token`/`method_definition_index` nulos
e corpos **não medidos** (U8). Os endereços de helper
`0x1b886e8`/`0x1b88694`/`0x1b88970`/`0x1b88980` recorrem nesta janela e são
referenciados, não assumidos. Nota de numeração: este filho não tem helper de
guarda, então U2 aqui é o unknown de regiões de exceção (no piloto, U2 era o
helper do Reset) — a diferença está registrada no próprio unknown.

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (46/46, 6/6, 6/6);
os campos/offsets Cpp2IL batem com a identidade do censo; o registro da fila
rev 1919 bate com a spec. `divergences: []` no contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (this nulo, nos dois estados). Mesmo endereço
  do U1 do piloto; é a última instrução da janela (`0x232b710`).
- **U2** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U3** — semântica do scheduler Unity (`WaitForSeconds`, pausa/timescale,
  durações zero/negativa/NaN/`+Infinity`, parada, destruição do host).
- **U4** — corpo/efeitos de `SetIdleAnimation()` (não está nesta janela).
- **U5** — extensão do corpo de MoveNext além dos 184 bytes da janela.
- **U6** — internos dos helpers (`0x1b886e8`, `0x1b88970`, `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose desta
  máquina é **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL; chamador que inicia a coroutine não recuperado.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor configurado de `_autoToggleBackDuration` (serializado por
  cena/prefab, fora da evidência local).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Se a coroutine for parada após o único yield, `SetIdleAnimation()` nunca
  roda — consequência direta do grafo medido, não observada em execução.
