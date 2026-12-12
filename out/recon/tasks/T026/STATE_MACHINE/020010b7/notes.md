# Notas — T026/STATE_MACHINE/020010b7 (filho 10/20 do sub-lote 7)

Máquina: `<TryShowRefundPopup>d__3`, typedef 4277, token `0x020010b7`,
dono `PWC.World.WorldPackRefundPopupManager`. Base: fila revisão 1919, main
HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1.036
   bytes, SHA `285cf1eacd9a7e52b33b35b7740b38dabb713719e798950a45c8e992a63d42f7`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **259/259 endereços alcançáveis, 37/37 calls,
   33/33 taken edges idênticos** ao `flow-census/020010b7.json` (SHA
   `19570e92bc426494d20c80766836f0b8c33b68be1d4d00d13ebb6cd94a33485e`).
   Janela `0x2104528..0x2104934`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Entrada: out var `[sp,#0xc]` (GamePopupType) zerado em `0x21045ec`
     antes do despacho. Despacho: `cmp #1`, `b.eq` estado 1
     (`0x210463c`), `cbnz` → `false` (outros estados).
   - Estado 0: `state=-1`; bool estático `_didUserRefundSucceeded`
     (GOT #0xa80, byte +0x8 — offset igual à linha 58 do `.cs`) já
     setado → `false` imediato, sem yield e sem popup. Senão, junta-se
     ao caminho do estado 1.
   - Estados 0/1: `IsDataReady` (`0x2104648`); falso → yield null,
     estado 1. Estado 1 **não** repete o teste do bool — mas o bool é
     re-checado após a chamada `0x2cf044c` (`0x21046d8-0x21046e0`).
   - Pronto: cadeia GOT (slot #0xa18, o mesmo de `02000e8b`/`02000e8f`)
     resolve o objeto de config; int em `+0x18` == 0 → `false`.
     Helper não resolvido `0x2cf044c` (`0x21046b0`, x0 = objeto +0x40,
     w1=0, x2=[GOT #0xaa0]) → x19; helper não resolvido `0x28f81f8`
     (`0x210471c`, x0 = `StorePackTypeToPopup`, x1 = [x19,#0x18], x2 =
     &out, x3=[GOT #0xa90]), forma TryGet: falso →
     `String.Concat` (`0x210484c`) + `Debug.LogError(concat, this)`
     (`0x210487c`, two-arg) e `false`.
   - Sucesso: `GamePopupsManager.PresentPopup(singleton, tipo, null, 1, 1, null)`
     (`0x2104770`) → popup; null (`op_Equality`, `0x21047a0`) ou
     type-check de runtime falho (comparação de vtable em
     `0x21047b4-0x21047dc`, GOT #0xaa8) → `Debug.LogError` one-arg
     (`0x2104808`) e `false`. Sucesso → Action `<>9__3_0` construída
     preguiçosamente se ausente (alloc `0x1b88970`, `Action..ctor`
     `0x2104900`, method ptr [GOT #0xab0], store com write barrier em
     `0x2104910-0x2104914`) e `RefundGamePopup.InitRefundPopup(popup, x19, action, null)`
     (`0x2104928`), depois `false`.
   - Nulos (config, resultado do lookup, dicionário, singleton) → helper
     `0x1b88980` (`0x2104930`).
3. **Cpp2IL** — `WorldPackRefundPopupManager.cs` (1.794 bytes, SHA
   `710370c6…`, verificado no `fetch_log.json`): classe `d__3` nas linhas
   20–55 (3 campos); `get_Current` Length 8 (linhas 29 e 35);
   `TryShowRefundPopup()` com `[IteratorStateMachine]` nas linhas 66–67;
   `StorePackTypeToPopup` estático +0x0 (linha 57),
   `_didUserRefundSucceeded` +0x8 (linha 58), `<>c.<>9__3_0` +0x8
   (linha 9).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 259 instr., 1.036 B, arestas, 37 calls | `flow-census/020010b7.json` + `.bin` | `19570e92…` / `285cf1ea…` |
| Desassembly MoveNext (esta rodada) | `020010b7/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/WorldPackRefundPopupManager.cs` | `710370c6…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks_rev1919.json` (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 7 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`; mais os 4 `input_refs` da fila, também
ausentes localmente e não usados.

## O que NÃO foi reaproveitado

Não existe contrato anterior para este filho. Primeiro contrato temporal da
máquina, construído nesta rodada. Os nomes dos callees gerenciados
(`IsDataReady`, `PresentPopup`, `op_Equality`, `LogError` ×2,
`String.Concat`, `Action..ctor`, `InitRefundPopup`) vêm dos
`metadata_targets` do próprio censo desta rodada; os dois helpers
`0x2cf044c`/`0x28f81f8` não têm metadados e são registrados como não
resolvidos (U11).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (oito sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (config, dicionário, singleton, Action).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `IsDataReady`.
- **U11** — helpers `0x2cf044c` / `0x28f81f8`.
- **U12** — identidade do objeto de config e significado do int `+0x18`.
- **U13** — semântica de `PresentPopup` / `InitRefundPopup`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext
(incluindo os estáticos +0x0/+0x8 e o cache `<>9__3_0` +0x8).

## Ressalvas para a revisão

- A função `TryShowRefundPopup` sozinha **não** certifica a coroutine; o
  done depende de revisão independente e de T024/T025 (U7).
- O reembolso que acontece enquanto a coroutine espera só é observado no
  frame após a config ficar pronta (o bool é re-checado após `0x2cf044c`,
  não a cada yield) — medido, não assumido.
