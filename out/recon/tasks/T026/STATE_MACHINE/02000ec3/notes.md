# Notas — T026/STATE_MACHINE/02000ec3 (sub-lote 10 do lote 2, T026)

Máquina: `<SyncPosition>d__75`, typedef 3777, token `0x02000ec3`,
dono `PWC.DragDropItemBase`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1008 bytes, SHA
`b9ed7a726b9c86971c4a2e397b9174b6723fd19d2022b856713c6a3eaabbcaf4`, re-verificado)
foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada
via pip — não é código do repo). A regeneração é **byte-idêntica** ao
`move-next.asm.txt` entregue (SHA `836e1269494f06caf560323ccee2811c0d1ccc78c5a72cfd99dd848daaa5cb33`).
Cruzamento com o censo: **252/252 endereços alcançáveis, 21/21 calls idênticos** ao
`census.json` (SHA `27a0dc5c01bc19876865f3129fdc0238b764d1b9d1b0fbe4a38f5923b3c18f4e`).
Janela `0x206c7d0..0x206cbc0`, status `bounded_flow_only`,
`complete_body_proven=false`, `exception_edges_recovered=false`,
`unknown_control=[]` (sem jump table, sem `br` indireto).

2. **Tabela de transições T0–T8** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x206c7e8`, `sub w9,w8,#1` / `cmp w9,#3` /
     `b.hs 0x206c870` — estados 1/2/3 retomam no corpo compartilhado; estado 0 vai
     para o setup em `0x206c874`; qualquer outro estado retorna `false` (T7).

   - Estado 0 (`0x206c874`): `state=-1` em `0x206c878` **antes** de qualquer
     trabalho; `IsDragging = true` (`+0x39`, owner.cs:57) em `0x206c884`;
     `_dragPositionOffset` (`+0x90`, owner.cs:72) recebe um Vector2 estático via
     GOT (identidade/valor não medidos, U10) e, se `_useDragPositionOffset`
     (`+0x61`), é recomputado a partir de `GetPointerPositionForDrag()` menos
     `_transform.position`, mais `(_onPointerDownPosition - _onBeginDragPosition)`
     se `_isPointerDown`, com X/Y zerados por `<IgnoreXDragOffset>` /
     `<IgnoreYDragOffset>`; junta-se ao corpo compartilhado em `0x206c80c`.

   - Retomada (estados 1/2/3, `0x206c800`): `state=-1` em `0x206c804`; gate
     `allowChangePosition` (`+0xb0`, owner.cs:76) em `0x206c80c` — falso rende
     estado 1 sem sincronizar neste frame.

   - Override (`0x206c814`): `GetPointerPositionForDrag()`; se
     `OverrideSyncPositionAction` (`+0xe0`, owner.cs:88) existir e retornar
     `true`, chama o virtual do slot `0x2e8` e rende estado 2; senão, caminho
     padrão (T4).

   - Caminho padrão (`0x206c930`): subtrai `_dragPositionOffset` (se
     `_useDragPositionOffset`); virtual do slot `0x2c8` com `+ _fixedOffset`;
     suavização se `_useSmoothOffset` (`t = clamp(deltaTime*15, 0, 1)`, lerp);
     clamp ao círculo de raio `_clampPositionDistance` em torno de
     `_initialPosition`; `_freezeX`/`_freezeY` substituem componentes pela
     posição atual do transform; virtual do slot `0x2d8`; `set_position`;
     virtual do slot `0x2e8`; rende estado 3.

   - **Os três estados de retomada (1/2/3) retomam no corpo idêntico** — o número
     do estado só registra por qual saída se rendeu; não muda o comportamento
     da retomada.

   - Yield (T6, `0x206cb88`): `Current = null` (`str xzr`), write barrier,
     `return true`, `state = w20` (1, 2 ou 3). **Todo yield é yield-return-null**
     (um frame); nenhum `WaitForSeconds` ou outro objeto de yield é criado.

   - Término (T7): só o despacho retorna `false` (estado fora de {0,1,2,3},
     incluindo -1 após um throw no meio do corpo). **Não há caminho de término
     dentro do corpo** — a coroutine rende para sempre até ser parada
     externamente (StopCoroutine/Dispose/destruição do host, não medidos).

   - Sumidouro de nulo: 7 `cbz` convergem para `BL 0x1b88980` em `0x206cbbc`
     (última instrução da janela); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só
     stubs no .cs, linhas 25/30/33/36/39; getters com hint `//Length: 8` nas
     linhas 15/21 — hint, não corpo medido). `StartSyncPosition` (owner.cs:360)
     e `StopSyncPosition` (owner.cs:362) também são stubs não medidos.

3. **Cpp2IL** — `owner.cs` (11818 bytes, SHA
`0c4cce14d08df59833e170167a0cc5d8695361be1748b35e567593fb7c2acc09`,
re-verificado): classe `d__75` nas linhas 6–41 (3 campos), factory
`SyncPosition` nas linhas 366–367 com `[IteratorStateMachine]`, campos do
`DragDropItemBase` usados conferidos por linha (ver `fields` e notas de
transição no `result.json`).

4. **Fila (cópia local rev 2087)** — registro do filho lido em
`batch-02/tasks-main.json` (SHA `dd1564be…`, igual ao SHA da base do lote):
estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
`lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper
StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, overloads
StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos, verificadas
nesta rodada contra o arquivo (guards e exception ctors conferem); o wrapper
de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 252 instr., 1008 B, arestas, 21 calls | `census.json` + `census.bin` | `27a0dc5c…` / `b9ed7a72…` |
| Desassembly MoveNext (esta rodada, byte-idêntico) | `move-next.asm.txt` | `836e1269…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `0c4cce14…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/tasks-main.json` (rev 2087) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Uma diferença só de rotulagem, sem divergência de conteúdo: o censo conta 37
arestas de branch contra 36 do desassembly independente — a 37ª aresta do censo
é o RET (`0x206cbb8 -> null`). Endereços 252/252 e calls 21/21 idênticos; a
instrução `ret` em `0x206cbb8` está presente nos dois. Registrada em
`result.json: divergences`.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — semântica exata nos 7 caminhos de nulo (`<>4__this`
  nulo na retomada e no estado 0; `_transform` nulo no offset do estado 0, na
  suavização, em `_freezeX`, `_freezeY` e no `set_position`).
- **U2** — Helper 0x1b8885c — semântica exata das 2 chamadas de guarda no caminho
  do clamp (0x206ca20, 0x206ca70).
- **U3** — Semântica do scheduler Unity para os yields nulos e o StartCoroutine
  — sem duração medida; ordem de retomada, pausa/timescale, destruição do host
  e despacho do StopCoroutine não observados.
- **U4** — Alvos de callback/virtual, efeitos, exceções: o alvo do delegate
  `OverrideSyncPositionAction` (identidade não resolvida) e os três slots de
  vtable 0x2c8/0x2d8/0x2e8 (alvos plausíveis — `GetDragPositionForThisFramePreModifications`,
  `GetDragPositionForThisFramePostModifications`, `OnSyncPosition` — são hipóteses
  por assinatura/ordem, NÃO certificados); se/quando `OnSyncPositionAction`
  (+0xd8) é invocado está fora desta janela.
- **U5** — Regiões de exceção completas e corpos completos de todos os métodos
  da máquina (só o MoveNext foi medido, e só dentro da janela de inspeção).
- **U6** — Internos dos helpers (0x1b886e8 lazy class init em 4 sítios, 0x1b88694
  write barrier, 0x1b88980 sumidouro de nulo). Nenhum helper de alocação é
  chamado nesta janela (o MoveNext não aloca nada).
- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale
  e despacho de cancelamento — externos a esta máquina. Diferente dos filhos do
  piloto, Dispose NÃO pode ser afirmado como um único RET aqui.
- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset
  além dos stubs do .cs; em particular se a factory passa estado 0, o que o
  Dispose limpa (se limpar algo), o que `get_Current` retorna, se Reset lança,
  e como a coroutine é iniciada/parada (corpos de StartSyncPosition/
  StopSyncPosition, call site do StartCoroutine, comportamento com host nulo).
- **U9** — Dependências T022, T023, T024, T025 — a certificação final do ciclo de
  vida desta máquina depende delas, e este trabalho delimitado NÃO espera a
  conclusão delas. T024 não reconciliado (bloqueador do aceite do pai);
  T025 parcial (bloqueador do aceite do pai); T022/T023 não foram examinados
  nesta rodada. Nenhuma dependência exigida está oculta ou fabricada.
- **U10** — Valores estáticos não medidos e detalhe de lanes: o Vector2 estático
  guardado como `_dragPositionOffset` (cadeia GOT 0x41ac000+0xb98, 0x206c8b4); o
  float estático em 0xb2f000+0xe98 (0x206ca7c) e o Vector2 estático via GOT
  0x41ac000+0xde0 (0x206cad8) no caminho do clamp; e o mapeamento exato de lanes
  do reload da posição atual no passo de suavização (0x206c9ac–0x206c9cc).
- **U11** — Cobertura global — este contrato cobre exatamente uma máquina;
  nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os
  1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada,
  parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O gate desta rodada (`gate.py`, neste diretório) verifica: todo endereço citado
  em `evidence_sites`/`calls[]`/prosa é instrução real da janela; toda linha .cs
  citada resolve para declaração real (não `[DebuggerHidden]`/branco); todo
  `evidence_sites` existe. Resultado: **PASS** (ver `gate.py`).
