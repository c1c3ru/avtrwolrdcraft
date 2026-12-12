# Notas — T026/STATE_MACHINE/0200151f (filho 9/20 do sub-lote 8)

Máquina: `<WaitForDropAreaEmpty>d__27`, typedef 5405, token `0x0200151f`,
dono `PWC.Level.LevelDropAreaEventOnItemDropHandler`. Base: main HEAD
`9491571f`, tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (14.551 bytes, SHA
     `26212cf15149435417dc9c4aa3241c18036ad88c4fec17adf4462a34e326481d`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (248 bytes, SHA
     `104d9b3f367c06059d5ca315334f270d2bedf5f527ed0ad06e7fdf31acad3d49`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (3.405 bytes, SHA
     `fddffec1177c48320fb59847b433983a9db5457f182d1943c18e037c37c1af78`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `bfbdd5924cb8530584b81359a9f2feeedb01a96560ac1c13e07630aeb3d25445`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `1a0999ba49000a5435169a964893054e2607d685b46f2c98268febe7c6e45ca6`): **62/62 endereços alcançáveis, 10/10 calls,
   6/6 taken edges idênticos**. Janela `0x2274028..0x2274120`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Sem dispatch virtual (`BLR`) e sem `StartCoroutine`.
   - Estado 0: `state=-1`; aloca o delegate do predicado e o constrói via
     helper `0x2b2b114` (x1 = `<>4__this`, x2 = palavra de método do tipo
     em GOT `0x41d7000+0xc8`); aloca `WaitUntil` e chama o `.ctor` com o
     delegate; yield: `Current` = o `WaitUntil`, `state=1` (store direto,
     não cauda compartilhada), `return true`.
   - Estado 1: `state=-1`; null-checks; `UnityEvent.Invoke` sobre
     `OnDropAreaEmptyAction` (`+0x38`); `return false`.
   - Nulls → helper `0x1b88980` (`0x227411c`, última instrução).
4. **Cpp2IL** — `LevelDropAreaEventOnItemDropHandler.cs` (3.405 bytes, SHA
   `fddffec1…`): classe `d__27` nas linhas 6–41 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current`
   com `Length: 8` (linhas 15 e 21, só hint); factory
   `WaitForDropAreaEmpty()` com `[IteratorStateMachine]` (linhas 102–103).
   Campo do dono usado: `OnDropAreaEmptyAction` (UnityEvent) `+0x38`
   (linha 50). O único método bool gerado pelo compilador para esta
   máquina é `<WaitForDropAreaEmpty>b__27_0()` (linha 76) — provável
   predicado do `WaitUntil`, mas a ligação NÃO é certificada (U12).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 62 instr., 248 B, arestas, 10 calls | `census.json` + `.bin` | `26212cf1…` / `104d9b3f…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `bfbdd5924cb8530584b81359a9f2feeedb01a96560ac1c13e07630aeb3d25445` (capstone 5.0.7) |
| Cross-check 62/62, 10/10, 6/6 | `crosscheck.json` | `1a0999ba49000a5435169a964893054e2607d685b46f2c98268febe7c6e45ca6` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `fddffec1…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (null-checks do estado 1).
- **U2** — resolvido para este filho: campos nomeados no `.cs`.
- **U3** — semântica do scheduler Unity (yield de `WaitUntil`, parada,
  destruição do host).
- **U4** — n/a: sem dispatch virtual; o `Invoke` do UnityEvent dispara
  listeners fora desta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — n/a: espera por predicado, sem duração.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper de construção de delegate `0x2b2b114`, tipo do delegate
  e ligação do predicado (provável `b__27_0`, não provado); corpo do
  predicado fora desta janela.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  avaliação do predicado por frame, parada e destruição do host vivem fora
  deste recorte.
- Detalhe digno de nota: o estado 0 NÃO faz null-check em `<>4__this`
  antes de usá-lo como alvo do delegate — a revisão pode querer conferir
  se o compilador realmente omitiu essa guarda (o desassembly mostra o uso
  direto em `0x22740a0`).
