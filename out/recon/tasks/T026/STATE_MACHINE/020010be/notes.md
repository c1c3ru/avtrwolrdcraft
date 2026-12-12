# Notas — T026/STATE_MACHINE/020010be (filho 12/20 do sub-lote 7)

Máquina: `<SetTime>d__7`, typedef 4284, token `0x020010be`,
dono `PWC.World.WorldTrainStationClock`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (428 bytes,
   SHA `8494cf1b7520640fd9f4e414444d09262eb0c7e2b2b2a4c8c79042fb849f04bd`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **107/107 endereços alcançáveis, 18/18 calls,
   12/12 taken edges idênticos** ao `flow-census/020010be.json` (SHA
   `9c119396bd489b18507aa430c1736c7fe78b2005b919b4e3b7eb054a0b098f46`).
   Janela `0x21055f0..0x210579c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly:
   - Despacho: `mov w0,wzr` (false padrão) antes do despacho; `cmp #1`,
     `b.eq` estado 1 (`0x2105780` → `state=-1`, `false`); `cbnz` →
     `false` (outros estados, sem escrita de estado).
   - Estado 0: `state=-1`; `DateTime.get_Now` (`0x2105668`, ANTES do
     null-check de `<>4__this` em `0x2105670`) na pilha `[sp,#8]`.
     Horas: `get_Hour` (`0x2105680`) → `(float)hour * -30.0f * literal`
     (literal em `0xb2fe20`, carregado em `0x2105688`, valor NÃO
     recuperado) → `Quaternion.Internal_FromEulerRad(0, 0, z)`
     (`0x21056a8`) → `_hours.localRotation` (`0x21056b8`); depois
     `_hoursLight.localRotation = _hours.localRotation` (get em
     `0x21056cc`, set em `0x21056dc` — read-back, não recomputo).
     Minutos: mesma forma com `get_Minute` (`0x21056ec`), `* -6.0f *
     literal`, `FromEulerRad` (`0x210570c`), `_minutes.localRotation`
     (`0x210571c`), `_minutesLight.localRotation =
     _minutes.localRotation` (get `0x2105730`, set `0x2105740`).
   - Depois: `new WaitForSeconds(1.0f)` (alloc `0x1b88970`, `.ctor`
     `0x2105760`, s0=1.0f) → Current, estado 1, `true`.
   - Estado 1: `state=-1`, `false` — os ponteiros NÃO são reajustados.
     A coroutine não é um ticker: não há loop de volta ao código dos
     ponteiros.
   - Nulos (this, ponteiros) → helper `0x1b88980` (`0x2105798`).
3. **Cpp2IL** — `WorldTrainStationClock.cs` (1.662 bytes, SHA `55a1c7e0…`,
   verificado no `fetch_log.json`): classe `d__7` nas linhas 6–41 (3
   campos); `get_Current` Length 8 (linhas 15 e 21); `SetTime()` com
   `[IteratorStateMachine]` nas linhas 58–59; constantes
   `_hoursToDegrees=30` (linha 43) e `_minutesToDegrees=6` (linha 44)
   — iguais aos imediatos -30.0f e -6.0f; `_hours` +0x20 (linha 46),
   `_hoursLight` +0x28 (linha 48), `_minutes` +0x30 (linha 50),
   `_minutesLight` +0x38 (linha 52).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 107 instr., 428 B, arestas, 18 calls | `flow-census/020010be.json` + `.bin` | `9c119396…` / `8494cf1b…` |
| Desassembly MoveNext (esta rodada) | `020010be/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/WorldTrainStationClock.cs` | `55a1c7e0…` |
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
(`get_Now`, `get_Hour`, `get_Minute`, `Internal_FromEulerRad`,
`set/get_localRotation`, `WaitForSeconds..ctor`) vêm dos `metadata_targets`
do próprio censo desta rodada. O literal `0xb2fe20` (candidato a
`Mathf.Deg2Rad`) NÃO foi afirmado: seu valor não está na evidência local
(U10).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U10)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (um site).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (só guards de init e o tipo WaitForSeconds).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — valor e identidade do literal float em `0xb2fe20`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext
(incluindo os quatro ponteiros +0x20/+0x28/+0x30/+0x38 e as constantes
30/6).

## Ressalvas para a revisão

- A função `SetTime` sozinha **não** certifica a coroutine; o done depende
  de revisão independente e de T024/T025 (U7).
- Os ponteiros são ajustados exatamente uma vez (estado 0); o yield de 1s
  não reinicia o ajuste — quem esperava um ticker deve revisar essa
  leitura.
