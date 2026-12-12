# Notas — T026/STATE_MACHINE/02000fbc (filho 8/20 do sub-lote 7)

Máquina: `<WaitForRecordingToBeAvailableForPreview>d__40`, typedef 4026,
token `0x02000fbc`, dono `PWC.LevelScreenRecording.ScreenRecordingManager`.
Base: fila revisão 1919, main HEAD `9491571f`, filho em estado `pending`,
disposição `required_historical_169`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (172 bytes,
   SHA `85866e729779a4e962c3e97a1edb7343803431d110c4396607b8bb83d599c16a`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**.
   Resultado salvo em `move-next.asm.txt`.
   Cruzamento com o censo: **43/43 endereços alcançáveis, 3/3 calls,
   6/6 taken edges idênticos** ao `flow-census/02000fbc.json` (SHA
   `071de3ae2ab342d86e6e4f9fefb3dc524ec40fe271b14a7ec0ea62b30bdc7c34`).
   Janela `0x20aeb20..0x20aebcc`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T7** construída sobre esse desassembly:
   - Despacho: `cmp #1`, `b.eq` estado 1 (`0x20aeb74`), `cbnz` → `false`;
     estado 0 cai no caminho compartilhado.
   - Estado 0: `timer = 0.0f` (+0x28), `state=-1`; estado 1: carrega o
     timer e `state=-1`. Ambos: `timer += Time.get_deltaTime()`
     (`0x20aeb84`, metadados do censo: `UnityEngine.Time.get_deltaTime`,
     token `0x06000819`, mdi 87153); `fcmp` com 5.0f; abaixo → yield
     null, estado 1; >= 5.0 → `false`.
   - NaN em deltaTime → `timer` vira NaN e o `fcmp` desordenado nunca
     toma `b.ge`: yields para sempre. +Inf → termina no frame.
   - **Nenhum predicado de disponibilidade é avaliado**: a única chamada
     gerenciada na janela é `get_deltaTime`; nenhum objeto é carregado,
     nenhuma flag é lida, nenhum callback existe.
3. **Cpp2IL** — `ScreenRecordingManager.cs` (9.550 bytes, SHA
   `6d095dab…`, verificado no `fetch_log.json`): classe `d__40` nas
   linhas 150–186 (4 campos: `<>1__state` 0x10, `<>2__current` 0x18,
   `<>4__this` 0x20, `<timer>5__2` 0x28); `get_Current` Length 8 (linhas
   160 e 166); `WaitForRecordingToBeAvailableForPreview()` com
   `[IteratorStateMachine]` nas linhas 359–360. **Correção à nota de
   trabalho anterior**: `d__40` TEM campo `<>4__this` (linha 154,
   offset 0x20) — `MoveNext` simplesmente nunca o lê.
4. **Fila (rev 1919)** — registro lido em `tasks_rev1919.json`: estado
   `pending`, deps `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 43 instr., 172 B, arestas, 3 calls | `flow-census/02000fbc.json` + `.bin` | `071de3ae…` / `85866e72…` |
| Desassembly MoveNext (esta rodada) | `02000fbc/move-next.asm.txt` | ver `fetch_log.json` |
| Classe/campos/métodos Cpp2IL | `diffablecs/Assembly-CSharp/PWC/LevelScreenRecording/ScreenRecordingManager.cs` | `6d095dab…` |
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
máquina, construído nesta rodada. O nome da factory promete "esperar até a
prévia estar disponível", mas o desassembly medido não contém nenhum teste
de disponibilidade — o contrato certifica uma espera fixa de 5.0s e registra
a divergência, sem importar a semântica do nome.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U10)

- **U1** — helper `0x1b88980` (não chamado nesta janela).
- **U2** — helper `0x1b8885c` (não chamado nesta janela).
- **U3** — internos dos helpers de runtime.
- **U4** — semântica do scheduler Unity; não observada.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — factory/ctor/Dispose/get_Current/Reset além dos stubs do `.cs`.
- **U7 — dependências T022/T023/T024/T025**.
- **U8** — identidades GOT (só o guard de init; nenhum objeto resolvido).
- **U9** — cobertura global: 1 das 449 máquinas.
- **U10** — onde (se é que existe) a disponibilidade da prévia é checada.

## Divergências encontradas

**Nenhum predicado de disponibilidade na janela medida.** Apesar do nome
`WaitForRecordingToBeAvailableForPreview`, as 43 instruções alcançáveis
pelo censo contêm apenas `Time.get_deltaTime` como chamada gerenciada. A
espera certificada é fixa (5.0s de deltaTime acumulado), não condicional.

## Ressalvas para a revisão

- A função `WaitForRecordingToBeAvailableForPreview` sozinha **não**
  certifica a coroutine; o done depende de revisão independente e de
  T024/T025 (U7).
- `<>4__this` existe na classe mas nunca é lido por `MoveNext`; não há
  caminho de null-this na janela.
