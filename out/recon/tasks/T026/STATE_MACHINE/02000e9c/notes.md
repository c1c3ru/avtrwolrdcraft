# Notas — T026/STATE_MACHINE/02000e9c (filho 5/20 do sub-lote 7)

Máquina: `<Start>d__3`, typedef 3738, token `0x02000e9c`,
dono `PWC.LevelToggleViewSpriteRendererForInventoryFlag`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (444 bytes,
   SHA `c52acd1c78b2f1cfcface41deee82bb286c7b341b3e3ac2c8d4f2bb50f47ba81`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **111/111 endereços alcançáveis, 16/16 calls,
   19/19 taken edges idênticos** ao `flow-census/02000e9c.json` (SHA
   `4663994cd9b5fea3e057be642494a4faf0137ce053279a21ad8bfc441187e912`).
   Janela `0x205f6c8..0x205f884`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.eq 0x205f730` (estado 1), `cbnz -> 0x205f86c`
     (outros estados → `false`).
   - Estado 0: `state=-1`; `get_IsEditor` (`0x205f724`); não-editor →
     checagem de flag (`0x205f7d8`) sem yield.
   - Editor (estado 0 ou 1): null-check GOT (slot #0x7b8);
     nulo → yield null, estado 1; não-nulo → checagem de flag.
     Estado 1 **não** repete `IsEditor`.
   - Checagem de flag: o receiver de `ContainsFlagType` (`0x205f83c`) é
     resolvido pela **mesma** cadeia GOT #0x7b8 do null-check (medido duas
     vezes na janela: `0x205f738-0x205f7a8` e `0x205f7d8-0x205f830`);
     `ContainsFlagType(receiver, this._requiredFlagType)` falso → `false`
     sem tocar nos renderers; verdadeiro → `set_enabled(_from, false)`
     (`0x205f854`) e depois `set_enabled(_to, true)` (`0x205f868`), cada
     renderer com null-check imediatamente antes da sua chamada.
   - Nulos (this, receiver, renderers) → helper `0x1b88980` (`0x205f880`).
3. **Cpp2IL** — `LevelToggleViewSpriteRendererForInventoryFlag.cs` (1.536
   bytes, SHA verificado no `fetch_log.json`): classe `d__3` nas linhas
   6–41 (3 campos); `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` na linha 52; campos do dono nas linhas 44–48
   (`_fromSpriteRenderer` 0x20, `_requiredFlagType` 0x28,
   `_toSpriteRenderer` 0x30).
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 111 instr., 444 B, arestas, 16 calls | `flow-census/02000e9c.json` + `.bin` | `4663994c…` / `c52acd1c…` |
| Desassembly MoveNext (esta rodada) | `02000e9c/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/LevelToggleViewSpriteRendererForInventoryFlag.cs` | ver `fetch_log.json` |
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
máquina, construído nesta rodada. A identidade do receiver de
`ContainsFlagType` com o objeto do null-check foi estabelecida por medir as
duas cadeias GOT (mesmo slot #0x7b8, mesmas derivacões `[x0,#0xb8]` →
`[x8,#8]`), não por assumir.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (cinco sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidade do objeto GOT #0x7b8.
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do receiver (mesma cadeia GOT do null-check).
- **U12** — semântica de `ContainsFlagType`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- A ordem dos dois `set_enabled` (from=false antes de to=true) e os
  null-checks individuais foram medidos; os efeitos visuais (o que cada
  renderer mostra) não foram observados.
