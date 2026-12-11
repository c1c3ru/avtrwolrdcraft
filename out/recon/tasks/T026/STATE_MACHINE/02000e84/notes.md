# Notas — T026/STATE_MACHINE/02000e84 (filho 1/20 do sub-lote 7)

Máquina: `<Start>d__1`, typedef 3714, token `0x02000e84`,
dono `Game.Home.HomeNewBadge`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (232 bytes,
   SHA `31fb603f9c8bd5fa06c77fca197b4225a52545daa090ea1bd60ff803706e8a1`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **58/58 endereços alcançáveis, 8/8 calls,
   9/9 taken edges idênticos** ao `flow-census/02000e84.json` (SHA
   `ad4be64035f0f7fd2b089bd0f722d531e2ed907e13c7f98627354881a9b2fad5`).
   Janela `0x2057594..0x205767c`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho: `ldr state` em `0x20575cc`, `cmp #1`, `b.eq 0x20575f8`
     (estado 1), `cbnz -> 0x2057668` (qualquer outro estado → `false`).
     `<>4__this` é carregado em `0x20575d0`, antes do despacho.
   - Estado 0: `state=-1` em `0x20575e8` **antes** de `get_IsEditor`
     (`0x20575ec`); não-editor → caminho de `Init()` (`0x2057664`) e
     `return false` sem nenhum yield.
   - Editor (estado 0 ou 1): cadeia GOT carrega o objeto comparado;
     `Object.op_Equality(objeto, null)` em `0x2057638`; nulo → yield
     (`Current = null`, `state = 1`, `return true`); não-nulo → `Init()` e
     `return false`. Estado 1 **não** repete o teste de `IsEditor`.
   - `<>4__this` nulo no caminho de `Init` → helper `0x1b88980`
     (`0x2057678`, última palavra da janela).
3. **Cpp2IL** — `HomeNewBadge.cs` (1.284 bytes, SHA verificado no
   `fetch_log.json`): classe `d__1` nas linhas 6–41 (3 campos:
   `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20);
   `get_Current` Length 8 (linhas 15 e 21); `Start()` com
   `[IteratorStateMachine]` na linha 50; `Init()` stub; `_view` linha 44.
4. **Fila (rev 1919)** — registro do filho lido em
   `tasks_rev1919.json` (SHA
   `860d3e96b154e3dee48243d5f2ba1fb7e7ee00fccaf18c870c97092b6a100502`):
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 58 instr., 232 B, arestas, 8 calls | `flow-census/02000e84.json` + `.bin` | `ad4be640…` / `31fb603f…` |
| Desassembly MoveNext (esta rodada) | `02000e84/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/Game/Home/HomeNewBadge.cs` | ver `fetch_log.json` |
| Estado pending, deps T022–T025, 0 attempts | `tasks_rev1919.json` (rev 1919) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 7 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | modelo apenas |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado

Não existe contrato anterior para este filho (diferente do piloto
`02000278`, que tinha `t026_condition.json`). Este é o primeiro contrato
temporal da máquina, construído nesta rodada a partir do `.bin`/`.json`
verificados e do `.cs` do dono. Nada foi copiado de outro filho: a
semelhança estrutural com `020010cb`/`020010d0` (mesmo padrão
IsEditor → null-check → Init) foi observada, não assumida — cada site foi
re-medido neste desassembly.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (`<>4__this` nulo). Mesmo endereço do U1 do piloto.
- **U2** — helper `0x1b8885c` (chamado quando `[x0,#0xe0]==0` na cadeia de carga).
- **U3** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`).
- **U4** — semântica do scheduler Unity (`yield null` = um frame; parada,
  destruição do host); não observada.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`
  (Dispose **não** é afirmado como no-op aqui — corpo não medido).
- **U7 — dependências T022/T023/T024/T025** (T024 sem reconciliação, T025
  parcial; T022/T023 não examinados).
- **U8** — identidade do objeto GOT comparado por `op_Equality`.
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — efeitos de `HomeNewBadge.Init()`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte.
- `Dispose`/`Reset`/factory não foram medidos — o contrato cobre o grafo
  local de `MoveNext` mais a fronteira de entrada; o done depende de
  revisão independente e de T024/T025 (U7).
