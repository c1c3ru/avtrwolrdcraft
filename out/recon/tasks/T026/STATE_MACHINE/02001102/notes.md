# Notas — T026/STATE_MACHINE/02001102 (filho 19/20 do sub-lote 7)

Máquina: `<Start>d__38`, typedef 4352, token `0x02001102`,
dono `PWC.LevelPhone.VehicleContent`. Base: fila revisão 1919,
main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (984 bytes,
   SHA `888f536a9d2ea489796fea148d8f3dc435d157ca98753b758e8c4cbe77cf9bfa`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **234/234 endereços alcançáveis, 37/37 calls,
   37/37 taken edges idênticos** ao `flow-census/02001102.json` (SHA
   `065aeaf30ac023935c1eceb7ccb4dd25079cf0b5eec6cd8c62fecd22b47cdc91`).
   O decode linear produziu 12 instruções extras não-alcançáveis (11 stubs
   `b #0x211aa44` em `0x211aa18-0x211aa40` + `mov x20,x0` em `0x211aa88`) —
   exclusão confirmada pelo censo, não contradição (ver "Divergências").
   Janela `0x211a6e0..0x211aab8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T10** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.eq` estado 1 (`0x211a7ac`), `cbnz` →
     `false`. Estado 0: `state=-1`, `i = 0`. Estado 1: `i += 1` **antes**
     do loop head.
   - Loop head (`0x211a7c0`): `<>4__this` → `_generalVehicleData`
     (+0x58) → lista (+0x18) → count (+0x18); `i >= count` → `false`.
     `b.hs` → helper de bounds-check `0x1b88988` (`0x211aa08`).
   - Por página: elemento `list[i]`; string via cadeia GOT #0x3c8
     (`[x8,#0x20]`); struct via helper `0x2cf12b4` (`0x211a854`),
     copiado para `sp+0x30/sp+0x40`; enumerador via `0x29c0b20`
     (`0x211a898`).
   - Loop interno (`0x211a890`): filtro `[elem,#0x24]==1` E
     `[elem,#0x20]-1<=1`; item que passa roda
     `TryGetStorePackTypeFromPackName` (`0x211a8e8`, mdi 22603),
     `TryGetPrefabGuidForStorePackType` (`0x211a8fc`, mdi 7884),
     `TryGetPackItems` (`0x211a95c`, mdi 25686), predicado `0x2b5aab0`
     (`0x211a974`) e helper `0x286d918` (`0x211a9a0`, retorno IGNORADO)
     — depois cai no dispose + yield. Enumerador esgotado → mesmo
     dispose + yield. **Um yield por página**, independente dos matches.
   - Tail handler (`0x211aa14..0x211aab4`, mesma forma que `020010c1`):
     dispose do enumerador, chamadas a `0x3f939e0`/`0x3f939f0`/
     `0x1c4d150`/`0x1b88978`/`0x1914dc0`; detalhe medido: se `x21==0` no
     primeiro caminho, desvia para o caminho de yield (`0x211a9b8`).
   - Nulos → helper `0x1b88980` (6 sites).
3. **Cpp2IL** — `VehicleContent.cs` (7.600 bytes, SHA `6472014b…`,
   verificado no `fetch_log.json`): classe `d__38` nas linhas 88–124
   (4 campos, incl. `<i>5__2` 0x28); `get_Current` Length 8 (linhas 98 e
   104); `Start()` com `[IteratorStateMachine]` nas linhas 284–285.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 234 instr., 984 B, arestas, 37 calls | `flow-census/02001102.json` + `.bin` | `065aeaf3…` / `888f536a…` |
| Desassembly MoveNext (esta rodada) | `02001102/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/LevelPhone/VehicleContent.cs` | `6472014b…` |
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
máquina, construído nesta rodada. A forma do tail handler é a mesma de
`020010c1` (medida, não assumida); o resto da máquina é próprio deste
filho.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos); **U1b** — `0x1b88988` (bounds).
- **U2** — helper `0x1b8885c` (três sites).
- **U3** — internos dos helpers de runtime e dos não-resolvidos.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e semântica do tail handler.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT.
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — identidades GOT (cadeias #0x3c8, #0xad8, #0xa90, #0xbf0, #0x7b8, #0x1f0, #0x4f0, #0xa70).
- **U11** — semântica dos helpers não-resolvidos.
- **U12** — semântica dos três lookups de store.
- **U13** — significado dos campos do filtro interno e da string do pack.

## Divergências encontradas

- **Exclusão confirmada pelo censo**: 12 instruções extras do decode linear
  (11 stubs `b #0x211aa44` + `mov x20,x0` em `0x211aa88`) não são alcançáveis
  pelo censo — nenhuma aresta entra ou sai delas. Não é contradição.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O retorno do helper `0x286d918` é ignorado — se ele é o efeito principal
  por item, sua semântica é desconhecida (U11).
