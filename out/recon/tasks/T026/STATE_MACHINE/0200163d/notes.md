# Notas — T026/STATE_MACHINE/0200163d (filho 15/20 do sub-lote 8)

Máquina: `<Operate>d__6`, typedef 5691, token `0x0200163d`,
dono `PWC.Level.LevelDrinkDispenserListener`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (13.453 bytes, SHA
     `8adf6a330d9212b1c55ee8d83bbbbbb65043f1dddbc9185862e61c828094fab5`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (224 bytes, SHA
     `5206db2083394a300dfbb509c48dfb76a0c42d3b1db682f785cae737c9a0e54e`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (1.866 bytes, SHA
     `28510d73d4952f717f6dc27527277d75ac29a8a39bf15c7fd9245b0a7d24ebb6`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `5f375ce91558c11dfba18fb26b0103824ea48ad1b338dd53ab1801eba00f6454`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `4a0708efe36c615e74d5431f9b9a8ee7e8c6b8626aaf872c0fd741b0b9f86386`): **56/56 endereços alcançáveis, 7/7 calls,
   7/7 taken edges idênticos**. Janela `0x22c8a00..0x22c8ae0`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Sem dispatch virtual (`BLR`) e sem `StartCoroutine`.
   - Estado 0: `state=-1`; `WaitForSeconds(_delay)` (float do campo
     `_delay`, carregado em `s8` antes da alocação — por isso `d8` é
     salvo no prólogo) → yield, `state=1`.
   - Estado 1: `state=-1`; `ParticleSystem.get_emission`;
     `EmissionModule.set_enabled(_isOn)` → `return false`. A máquina
     completa aqui.
   - Nulls → helper `0x1b88980` (`0x22c8adc`, última instrução).
4. **Cpp2IL** — `LevelDrinkDispenserListener.cs` (1.866 bytes, SHA
   `28510d73…`): classe `d__6` nas linhas 6–41 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current`
   com `Length: 8` (linhas 15 e 21, só hint); factory `Operate()` com
   `[IteratorStateMachine]` (linhas 62–63). Campos do dono usados, todos
   nomeados: `_particleSystem` `+0x28`, `_delay` `+0x30` (`[Min(0)]`
   float), `_isOn` `+0x34` (bool).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 56 instr., 224 B, arestas, 7 calls | `census.json` + `.bin` | `8adf6a33…` / `5206db20…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `5f375ce91558c11dfba18fb26b0103824ea48ad1b338dd53ab1801eba00f6454` (capstone 5.0.7) |
| Cross-check 56/56, 7/7, 7/7 | `crosscheck.json` | `4a0708efe36c615e74d5431f9b9a8ee7e8c6b8626aaf872c0fd741b0b9f86386` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `28510d73…` |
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

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para os campos usados (todos nomeados no `.cs`);
  valores de runtime de `_delay`/`_isOn` fora deste recorte.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — layout do struct `EmissionModule` usado por `set_enabled`.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
