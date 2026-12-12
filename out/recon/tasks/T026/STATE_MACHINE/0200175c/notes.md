# Notas — T026/STATE_MACHINE/0200175c (filho 4/9 do sub-lote 9)

Máquina: `<ShowRateAppWindowIfNeeded>d__23`, typedef 5978, token `0x0200175c`,
dono `PWC.Level.LevelNewAvatarManager`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA `55178ba458d6ffbfaafd6272235d7460adff0ad23eb997271490d7ea8f7cb3fc`
     (confere com a spec; 14.699 bytes).
   - `movenext.bin` — SHA `5d6cabe175bcdaa8895af5a62f57ca3a0941a835bc71e2f6944fb741c49f3973`
     (confere com o `inspection.sha256` do census; 248 bytes).
   - `owner.cs` (`PWC/Level/LevelNewAvatarManager.cs`) — SHA
     `c55be9c528793e421d4d4decac76ea423ac4718c90dffb0c556d62fb3589e08b`
     (3.910 bytes; mesmo arquivo/SHA do filho 0200175b, baixado e
     re-verificado de novo aqui).
2. **Desassembly independente de MoveNext** — o `.bin` (248 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em
   `move-next.asm.txt` (SHA
   `f5affab3fe36555d702123a22805c08159b7878198a365c745fbf8a09b6f3c07`).
   Cruzamento com o censo: **62/62 endereços alcançáveis, 8/8 calls,
   8/8 taken edges idênticos** ao `census.json`. Janela
   `0x2337568..0x2337660`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo + guarda lazy-init: flag em `0x44fe1e9`; se unset, um BL
     `0x1b886e8` (GOT slot `0xf80`).
   - Despacho: `state` em `0x2337594`, `cmp #1`, `b.eq 0x2337634` (estado 1),
     `cbnz -> 0x233764c` (qualquer outro estado → `false`). Esta máquina
     **não tem campo `<>4__this`** (só `<>1__state` e `<>2__current`).
   - Estado 0: `state=-1` em `0x23375a8`; segunda guarda lazy-init **dentro**
     do estado 0 (flag `0x44f9cce`, GOT slot `0x41ae000+0x6f0`); cadeia
     estática `x8 = [[[GOT 0x41ae000+0x6f0]], +0xb8], +8]`
     (`0x23375cc`–`0x23375dc`); nula → helper `0x1b88980` (`0x233765c`);
     byte de flag em `[x8,#0x20]` (`0x23375e4`): diferente de 0 → `return
     false` sem chamar `CanShowInGamePrompt`; `CanShowInGamePrompt`
     (`0x20b6740`, `0x23375f0`) falso → `return false`; ambos passando →
     `WaitForSeconds(2.0f)` — `fmov s0,#2.0` literal exato (`0x2337608`),
     `.ctor` (`0x3cd11cc`, `0x2337614`) — `Current = wait` (`0x2337618`,
     write barrier `0x2337624`), `state = 1` (`0x233762c`), `return true`.
     Único yield do grafo.
   - Estado 1: `state=-1` em `0x2337644`; `RateApp(0, 0)` (`0x1cb850c`,
     `0x2337648`, `w0=0`, `x1=0`, `x2=xzr`), `return false`. Sem segundo
     yield.
   - Sem delegates no MoveNext (nenhum `BLR` na janela).
4. **Cpp2IL** — `LevelNewAvatarManager.cs` (3.910 bytes, SHA `c55be9c5…`,
   re-verificado): classe `d__23` nas linhas 55–89 (só 2 campos, linhas
   57–58: `<>1__state` 0x10, `<>2__current` 0x18 — sem `<>4__this`, sem
   locais); `get_Current` com `Length: 8` nas linhas 63 e 69;
   `ShowRateAppWindowIfNeeded()` com
   `[IteratorStateMachine(typeof(<ShowRateAppWindowIfNeeded>d__23))]` nas
   linhas 136–137.
5. **Fila (rev 1919, baixada do main para o sub-lote)** — registro do filho:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`): identidades
   do wrapper StartCoroutine/StopCoroutine citadas só como externos. Esta
   máquina é a coroutine aninhada que o filho 3 (`0200175b`) yielda como
   `Current` (BL em `0x23374a4` lá) — os dois contratos são consistentes
   nesse ponto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 62 instr., 248 B, arestas, 8 calls | `census.json` + `movenext.bin` | `55178ba4…` / `5d6cabe1…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `f5affab3…` (capstone 5.0.7) |
| 2 campos, offsets, factory + `[IteratorStateMachine]` | `owner.cs` | `c55be9c5…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (62 instr., 248 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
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
referenciados, não assumidos. As identidades da cadeia estática e do byte de
flag `+0x20`, e os efeitos de `CanShowInGamePrompt`/`RateApp`, **não** foram
nomeados: só a cadeia de loads, o offset e os call sites foram medidos (U4).
Nota de numeração: esta janela não tem helper de guarda, então U2 aqui é o
unknown de regiões de exceção — a diferença está registrada no próprio
unknown (mesma convenção do filho 2).

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (62/62, 8/8, 8/8);
os campos/offsets Cpp2IL batem com a identidade do censo (inclusive a
ausência de `<>4__this`); o registro da fila rev 1919 bate com a spec.
`divergences: []` no contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (valor da cadeia estática nulo). Mesmo endereço
  do U1 do piloto; é a última instrução da janela (`0x233765c`). Esta
  máquina não tem `<>4__this` — o nulo é um valor estático, não `this`.
- **U2** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U3** — semântica do scheduler Unity (`WaitForSeconds(2.0f)`, pausa/
  timescale, parada, destruição do host).
- **U4** — identidades da cadeia estática e do byte `+0x20`; implementação/
  efeitos de `CanShowInGamePrompt`; significados dos argumentos e efeitos
  de `RateApp(0, 0)`.
- **U5** — extensão do corpo de MoveNext além dos 248 bytes da janela.
- **U6** — internos dos helpers (`0x1b886e8`, `0x1b88970`, `0x1b88694`).
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose desta
  máquina é **não medido**.
- **U8** — estrutura interna de factory/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — quem escreve o byte de flag `+0x20` e quando; se o resultado de
  `CanShowInGamePrompt` pode mudar entre o estado 0 e o `RateApp` do estado 1.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Se a coroutine for parada após o único yield, `RateApp()` nunca roda —
  consequência direta do grafo medido, não observada em execução.
