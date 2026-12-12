# Notas — T026/STATE_MACHINE/0200175b (filho 3/9 do sub-lote 9)

Máquina: `<OnLevelPrePostInitCoroutine>d__18`, typedef 5977, token `0x0200175b`,
dono `PWC.Level.LevelNewAvatarManager`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA `8293ae3937be993ce8b138d237ef4b3b39f2246758487273d1c5fc85e25f48ea`
     (confere com a spec; 14.062 bytes).
   - `movenext.bin` — SHA `7a59fd3915a7b165e4784c547ce2509b19f6cfa0d7fe4aee44c3ec2d736904d2`
     (confere com o `inspection.sha256` do census; 228 bytes).
   - `owner.cs` (`PWC/Level/LevelNewAvatarManager.cs`) — SHA
     `c55be9c528793e421d4d4decac76ea423ac4718c90dffb0c556d62fb3589e08b`
     (3.910 bytes).
2. **Desassembly independente de MoveNext** — o `.bin` (228 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `c289356868f081019469e908fce85a64188f0974069c9a0bddb2c74b5cd1167a`).
   Cruzamento com o censo: **57/57 endereços alcançáveis, 9/9 calls,
   7/7 taken edges idênticos** ao `census.json` (os 2 `BLR` batem por
   site+tipo; o alvo é o registrador `x9`, que o censo registra como
   `null`). Janela `0x2337438..0x233751c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo + guarda lazy-init: flag em `0x44fe1e8`; se unset, um BL
     `0x1b886e8` (GOT slot `0xbf0` — o mesmo slot dereferenciado no estado 1).
   - Despacho: `state` em `0x2337464`, `cmp #1`, `b.eq 0x23374c4` (estado 1),
     `cbnz -> 0x2337508` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x233747c`; `<>4__this` nulo → helper
     `0x1b88980` (`0x2337518`); duas chamadas virtuais por `BLR` — slots de
     vtable `+0x198` (`0x2337490`) e `+0x1a8` (`0x23374a0`), cada uma com
     `x0=this` e `x1` carregado do word adjacente do vtable; depois
     `ShowRateAppWindowIfNeeded()` (`0x2337280`, `0x23374a4`) e o
     `IEnumerator` retornado vira `Current` (`0x23374a8`, write barrier
     `0x23374b4`), `state = 1` (`0x23374bc`), `return true`. Único yield.
   - Estado 1: `state=-1` em `0x23374c8`; `<>4__this` nulo → helper
     `0x1b88980`; `get_gameObject` (`0x3cc84e4`, `0x23374d8`); guarda
     `[x8,#0xe0]` com helper `0x1b8885c` só se o word for 0 (`0x23374f8`);
     `DestroyGeneric(gameObject)` (`0x20826c4`, `0x2337504`, `x1=xzr`),
     `return false`. Sem segundo yield.
   - Sem `WaitForSeconds` e sem espera por tempo nesta máquina.
4. **Cpp2IL** — `LevelNewAvatarManager.cs` (3.910 bytes, SHA `c55be9c5…`,
   re-verificado): classe `d__18` nas linhas 17–52 (3 campos, linhas 19–21:
   `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20); `get_Current`
   com `Length: 8` nas linhas 26 e 32; `OnLevelPrePostInitCoroutine()` com
   `[IteratorStateMachine(typeof(<OnLevelPrePostInitCoroutine>d__18))]` nas
   linhas 129–130. O mesmo arquivo traz a máquina irmã `d__23` (filho 4 do
   sub-lote, linhas 54–87, sem campo `<>4__this`).
5. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`): identidades
   do wrapper StartCoroutine/StopCoroutine citadas só como externos; o
   chamador que inicia esta coroutine não foi recuperado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 57 instr., 228 B, arestas, 9 calls | `census.json` + `movenext.bin` | `8293ae39…` / `7a59fd39…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c2893568…` (capstone 5.0.7) |
| 3 campos, offsets, factory + `[IteratorStateMachine]` | `owner.cs` | `c55be9c5…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (57 instr., 228 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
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
`0x1b886e8`/`0x1b88694`/`0x1b8885c`/`0x1b88980` recorrem nesta janela e são
referenciados, não assumidos. Os dois alvos virtuais (`BLR`, slots
`+0x198`/`+0x1a8`) **não** foram identificados por nome: só os slots e a
forma da chamada foram medidos (U4). A hipótese de que sejam hooks virtuais
da classe (ex. `OnAvatarSpawnPrePostInit`/`OnAvatarSpawnPostInit`) está
marcada como hipótese, não como afirmação, no unknown U4.

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (57/57, 9/9, 7/7);
os campos/offsets Cpp2IL batem com a identidade do censo; o registro da fila
rev 1919 bate com a spec. `divergences: []` no contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (this nulo, nos dois estados). Mesmo endereço
  do U1 do piloto; é a última instrução da janela (`0x2337518`).
- **U2** — helper de guarda `0x1b8885c` (1 site, estado 1, condicionado a
  `[x8,#0xe0]==0`).
- **U3** — semântica do scheduler Unity (yield de coroutine aninhada,
  pausa/timescale, parada, destruição do host).
- **U4** — alvos/efeitos das duas chamadas virtuais (slots `+0x198`/`+0x1a8`)
  e de `DestroyGeneric`.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos dos helpers (`0x1b886e8`, `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose desta
  máquina é **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL; chamador que inicia a coroutine não recuperado.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — lifecycle da coroutine aninhada (filho 4 do mesmo sub-lote,
  `0200175c`); este contrato registra só o fato medido de que seu iterador é
  o `Current` do yield, e deve ser re-checado contra o contrato revisado
  daquele filho.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Se a coroutine for parada após o único yield, o GameObject **não** é
  destruído (`DestroyGeneric` nunca roda) — consequência direta do grafo
  medido, não observada em execução.
