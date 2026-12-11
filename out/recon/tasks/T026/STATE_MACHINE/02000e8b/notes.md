# Notas — T026/STATE_MACHINE/02000e8b (filho 3/20 do sub-lote 7)

Máquina: `<Start>d__4`, typedef 3721, token `0x02000e8b`,
dono `Game.Home.HomeScreenWidget`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (192 bytes,
   SHA `3289a8321c7fc0e972e554cb9f8c8e418a3ca145b3a4e6947b8420436d13bb24`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **48/48 endereços alcançáveis, 5/5 calls,
   9/9 taken edges idênticos** ao `flow-census/02000e8b.json` (SHA
   `53861e02a9af9403d8b8f0e0fec0b6213ba45fd82193a54508e6f5947220dc33`).
   Janela `0x20584b8..0x2058578`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho: `cmp #2` + `b.hs 0x2058548` — estados 0 e 1 compartilham o
     mesmo caminho (não há entrada separada de estado 1); estado >= 2
     (incl. -1, por ser unsigned) → `false`. Não há guarda lazy de
     class-init na entrada de MoveNext.
   - `state=-1` em `0x20584d8` **antes** de `IsDataReady` (`0x20584e0`);
     não-pronto → yield null, estado 1.
   - Pronto: cadeia GOT (slot #0xa18, o mesmo de `02000e8f`) resolve o
     objeto de config; byte em `+0x31` == 0 → `return false` sem
     `SetActive`; `<>4__this` ou `_view` nulos → helper `0x1b88980`
     (`0x2058574`); senão `GameObject.SetActive(_view, true)` em
     `0x2058544` e `return false`.
3. **Cpp2IL** — `HomeScreenWidget.cs` (1.585 bytes, SHA verificado no
   `fetch_log.json`): classe `d__4` nas linhas 6–41 (3 campos);
   `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` na linha 61; `_view` linha 44.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 48 instr., 192 B, arestas, 5 calls | `flow-census/02000e8b.json` + `.bin` | `53861e02…` / `3289a832…` |
| Desassembly MoveNext (esta rodada) | `02000e8b/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/Game/Home/HomeScreenWidget.cs` | ver `fetch_log.json` |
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
máquina, construído nesta rodada. A cadeia GOT #0xa18 é a mesma de
`02000e8f` (medido lá: int em `+0x2c`; aqui: byte em `+0x31`) — a
identidade do objeto continua desconhecida (U11) e não foi importada de
nenhum outro filho.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (nulos na cadeia de config / this / `_view`).
- **U2** — helper `0x1b8885c` (não chamado nesta janela).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidade do objeto GOT de config.
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `IsDataReady`.
- **U11** — identidade do objeto de config e significado do byte `+0x31`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- Diferente dos irmãos Home, esta máquina não tem `get_IsEditor` nem guarda
  lazy na entrada — o despacho `b.hs` e o caminho compartilhado 0/1 foram
  medidos, não assumidos.
