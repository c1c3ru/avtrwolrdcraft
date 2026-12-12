# Notas — T026/STATE_MACHINE/02001125 (filho 20/20 do sub-lote 7)

Máquina: `<DisplayTime>d__2`, typedef 4387, token `0x02001125`,
dono `PWC.LevelPhone.PhoneTime`. Base: fila revisão 1919,
main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (232 bytes,
   SHA `cd780ba1ee695363ade2f61b8739b552107eaab9bda2a0b9d330d152ee99c36b`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **58/58 endereços alcançáveis, 8/8 calls,
   5/5 taken edges idênticos** ao `flow-census/02001125.json` (SHA
   `4886bcb4f3cc09b4be48332b761ccf641212acf72cfe7e192474140e9fea3acb`).
   Janela `0x2122d18..0x2122e00`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.hi` → epílogo compartilhado (`0x2122de4`).
     Estados 0 e 1 compartilham UM bloco: `state=-1`;
     `DateTime.get_Now` (`0x2122d88`, mdi 37936) → `[sp,#8]`;
     `DateTime.ToString(&now, formato [GOT #0x820], 0)` (`0x2122dac`,
     mdi 37951); chamada virtual via `BLR` no vtable de `_text`
     (slot #0x5e8, `0x2122dc8`); `Current = null`, estado 1, `true`
     (epílogo: `cmp w21,#2; cset w0,lo` — `true` sse o estado ORIGINAL
     era < 2).
   - Detalhe medido: `get_Now` roda ANTES do null-check de
     `<>4__this`, e `ToString` roda ANTES do null-check de `_text`.
   - Nulos → helper `0x1b88980` (`0x2122dfc`).
   - **O ticker nunca termina por dentro**: T1 sempre retorna `true`
     para estados 0 e 1, e o estado após o yield é sempre 1.
3. **Cpp2IL** — `PhoneTime.cs` (1.369 bytes, SHA `b8dfcde1…`,
   verificado no `fetch_log.json`): classe `d__2` nas linhas 6–41
   (3 campos); `get_Current` Length 8 (linhas 15 e 21); `DisplayTime()`
   com `[IteratorStateMachine]` nas linhas 50–51.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr., 232 B, arestas, 8 calls | `flow-census/02001125.json` + `.bin` | `4886bcb4…` / `cd780ba1…` |
| Desassembly MoveNext (esta rodada) | `02001125/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/LevelPhone/PhoneTime.cs` | `b8dfcde1…` |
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
máquina, construído nesta rodada.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (um site).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (#0x430, #0x820).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — valor literal da string de formato de `ToString`.
- **U11** — alvo da chamada virtual em `_text` (slot #0x5e8).
- **U12** — semântica de `get_Now`/`ToString`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `DisplayTime` sozinha **não** certifica a coroutine; o done
  depende de revisão independente e de T024/T025 (U7).
- Sem um stop externo, este ticker roda para sempre (um update de texto por
  frame) — medido, não assumido.
