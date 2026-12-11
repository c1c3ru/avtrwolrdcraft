# Notas — T026/STATE_MACHINE/020010c5 (filho 14/20 do sub-lote 7)

Máquina: `<Start>d__23`, typedef 4291, token `0x020010c5`,
dono `PWC.World.Buildings.WorldBuilding`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (580 bytes,
   SHA `7a906eb4663efb884a914427dff3d4a21f48e4fbac0380ba0ec20e988d3570ec`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **145/145 endereços alcançáveis, 23/23 calls,
   20/20 taken edges idênticos** ao `flow-census/020010c5.json` (SHA
   `4f2a30430224bb008f3aa4b076c3dbd51a3bece6ad92536b95afafc14321705d`).
   Janela `0x21096f0..0x2109934`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Entrada: out var `[sp,#8]` zerado antes do despacho. Despacho:
     `cmp #1`, `b.eq` estado 1 (`0x2109848`), `cbnz` → `false`.
   - Estado 0: `state=-1`; delegate via helper `0x287d710` (method ptr
     [GOT #0xbd8]); `WorldManager.Instance.add_OnGameUnlockedValueChangeAction(Instance, delegate)`
     (`0x21097dc`, Instance = estático +0x8 via GOT #0x350 — offset igual
     a `<Instance>k__BackingField`, WorldManager.cs linha 47);
     `PlayIdleTweens(this)` (`0x21097e8`); byte estático em +0x18 (GOT
     #0xf10) setado → `HasResettableLevels(this)` (`0x2109828`); se
     verdadeiro → `AddResetLevelsButtons(this)` (`0x2109834`).
   - Depois: `get_IsEditor` (`0x210983c`); editor → caminho do estado 1;
     não-editor → caminho terminal, sem yield.
   - Caminho do estado 1: cadeia GOT #0x7b8 resolve o singleton (campo
     estático +0x8); `op_Equality` (`0x21098cc`); não-nulo → yield null,
     estado 1; nulo → caminho terminal.
   - Caminho terminal: helper não resolvido `0x24f17fc` (`0x2109908`,
     x0=this, x1=&out, x2=[GOT #0xd08]); falso → `false`; verdadeiro e
     out não-nulo → `WorldBuildingBatches.ActiveAsstes(out)` (`0x2109918`,
     retorno descartado) e `false`.
   - Nulos (Instance, this, out) → helper `0x1b88980` (`0x2109930`).
3. **Cpp2IL** — `WorldBuilding.cs` (4.384 bytes, SHA `c451d8ff…`,
   verificado no `fetch_log.json`): classe `d__23` nas linhas 23–58 (3
   campos); `get_Current` Length 8 (linhas 32 e 38); `Start()` com
   `[IteratorStateMachine]` nas linhas 156–157.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 145 instr., 580 B, arestas, 23 calls | `flow-census/020010c5.json` + `.bin` | `4f2a3043…` / `7a906eb4…` |
| Desassembly MoveNext (esta rodada) | `020010c5/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/World/Buildings/WorldBuilding.cs` | `c451d8ff…` |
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
(`add_OnGameUnlockedValueChangeAction`, `PlayIdleTweens`,
`HasResettableLevels`, `AddResetLevelsButtons`, `get_IsEditor`,
`op_Equality`, `ActiveAsstes`) vêm dos `metadata_targets` do próprio censo
desta rodada; os helpers `0x287d710`/`0x24f17fc` não têm metadados e são
registrados como não resolvidos (U12). A grafia `ActiveAsstes` é a do
censo, mantida verbatim.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (nulos).
- **U2** — helper `0x1b8885c` (três sites).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (Instance, singleton, byte +0x18).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — semântica de `get_IsEditor`.
- **U11** — identidade do singleton e do dono do byte +0x18.
- **U12** — helpers `0x24f17fc` / `0x287d710`.
- **U13** — semântica de `PlayIdleTweens` / `HasResettableLevels` /
  `AddResetLevelsButtons` / `ActiveAsstes`.

## Divergências encontradas

Nenhuma: censo == desassembly, offsets Cpp2IL == offsets usados por MoveNext.

## Ressalvas para a revisão

- A função `Start` sozinha **não** certifica a coroutine; o done depende de
  revisão independente e de T024/T025 (U7).
- O setup do estado 0 (subscription + tweens + botões) acontece também no
  caminho não-editor, antes do teste de `IsEditor` — medido, não assumido.
  A subscription nunca é removida nesta janela.
