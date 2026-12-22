# Notas — T026/STATE_MACHINE/02001388 (filho 5/5 do lote 20)

Máquina: `<Init>d__7`, typedef 4998, token `0x02001388`, dono
`PWC.QA.Level.LevelQAManager`. Base: fila revisão 2210, main HEAD
`5b583264`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado. PR #204 (lote 3) ainda aberta, não mergeada.

**Veredito: `partial` — o filho SEGUE PENDING, documentado.** A revisão
da exclusão NÃO fecha: a prova de que nenhuma dependência exigida se
esconde atrás da exclusão é `NOT PROVEN`. Este registro documenta
por quê, com o que foi medido, e o que resolveria. **Não é um contrato
de lifecycle**: nenhum estado, transição, yield, término/erro/
cancelamento ou fronteira temporal é certificado. O aceite do pai para
certificação de lifecycle NÃO está atendido por este registro — e não é
alegado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `out/recon/t026-flow-census/02001388.json`
   (51.448 bytes, SHA `4c25e7b089b5c0539c16bb50e4462d83740204892f727e0fd3f5b3e62099c569`,
   confere exatamente com a spec; o campo `bytes: 7232` da spec é o
   `inspection.bytes`, não o tamanho do arquivo JSON — ver D2):
   status `bounded_flow_only`, `semantic_completion: false`,
   `can_accept_machine: false`, 235 instruções alcançáveis, 64 calls,
   237 instruction edges, `unknown_control: 0`,
   `exception_edges_recovered: false`, `complete_body_proven: false`.
   Método MoveNext: `method_definition_index` 28407, token `0x06006ef8`,
   rid 28408, slot 6, flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, vaddr `0x21ed1b8`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Janela de inspeção:
   start `0x21ed1b8`, exclusive stop `0x21eedf8`, 7232 bytes, SHA
   `fbe44ec4ce4e63b46c548301c1331010cf547bda77daf0354ff7e6f912404e1b`,
   `next_metadata_start` `0x21eedf8`, `capped: false`.
   **Os 64 calls do censo são TODOS para o mesmo alvo, `0x1b886e8`
   (lazy class-init helper), e o censo NÃO nomeia NENHUM alvo
   (0 `metadata_targets`).**
2. **`.bin` do censo** — `out/recon/t026-flow-census/02001388.bin`
   (7232 bytes, SHA `fbe44ec4…`, confere com `inspection.sha256`).
   Re-desmontado de forma independente com capstone 5.0.7 (AArch64 LE):
   **1808 instruções na janela; só 235 batem com o conjunto
   alcançável do censo; 1573 estão fora dele**, em 3 blocos:
   `0x21ed534–0x21ee99c` (1307 instr — o corpo real do MoveNext),
   `0x21ee9c8–0x21eed8c` (242 instr — landing-pad/finally) e
   `0x21eed98–0x21eedf4` (24 instr — tail). Contagem strict no
   conjunto alcançável: só 3 branches (tbnz 1, b.hi 1, b 1) e RET
   separado: exatamente 1, em `0x21ee9c4` — RET nunca contado como
   taken. Há 1 branch indireto `br x10` em `0x21ed530` (o dispatch
   do switch, alcançável).
3. **Dispatch de estados (jump table) — e o buraco do censo** —
   `tbnz` em `0x21ed1ec` para `0x21ed4f8` (check de flag de init),
   depois: `ldr w8, [x19, #0x10]` (estado); `cmp w8, #9`;
   `b.hi #0x21eed90` (handler fora de faixa, alcançável: `mov w0, wzr`
   + `b #0x21ee9a0`); switch: `adrp x9, #0xb56000` /
   `add x9, x9, #0x5d6` / `adr x10, #0x21ed534` /
   `ldrh w11, [x9, x8, lsl #1]` / `add x10, x10, x11, lsl #2` /
   `br x10` (`0x21ed51c–0x21ed530`): offsets de 16 bits em `.rodata`,
   10 estados (0–9). **O censo NÃO seguiu o `br x10`**: todo o corpo
   dos 10 casos (1307 instruções, 176 BL + 7 BLR) está fora do
   conjunto alcançável e fora da lista de calls, apesar de
   `unknown_control: 0` (ver D3/U4). É o maior buraco de cobertura
   de censo deste lote (no filho 020000dd foram 438/3444; aqui
   1573/1808).
4. **Calls — os do censo, re-verificados; e os 259 fora dele** — os
   64 call sites do censo foram confirmados pelo capstone (64 BL,
   todos para `0x1b886e8`). Independente disso, o capstone encontra
   **259 call sites nas regiões excluídas do censo: 252 BL para 72
   alvos distintos + 7 BLR (chamadas indiretas de delegate, via
   x8/x9)** — inventário completo em `result.json`
   (`disassembly.unreachable_calls_inventory`, com file_offsets
   derivados do delta do lote). Dominantes: helpers il2cpp
   (`0x1b88980` ×63, `0x1b88970` ×27, `0x1b88694` ×25, `0x1b8885c`
   ×21) e métodos gerenciados (`0x3cd11cc` ×9, `0x28802a0` ×4,
   `0x2ca4ea4` ×4, `0x1b88978` ×4, `0x24f17fc`/`0x21ec690`/`0x24f0b84`/
   `0x3ccab90`/`0x3cc79fc`/`0x3f313b0`/`0x3f30380` ×3 cada, mais 60
   alvos com 1–2 sites, incluindo métodos do mesmo assembly
   `0x21ecc3c`, `0x21ed02c`, `0x21eedf8` (= `next_metadata_start`),
   stubs PLT `0x3f939e0`/`0x3f939f0`, helpers `0x1c4d150`/`0x1914dc0`/
   `0x1916ddc` e wrappers genéricos conhecidos `0x2cf071c`/`0x2cf044c`/
   `0x2cefee8`. 8 alvos sondados somente-leitura no `.so` do repo
   (128 B cada, `probe_*.bin`, todos desmontam como código real,
   32/32): `0x3cd11cc`, `0x21ec690`, `0x21ed02c`, `0x21eedf8`,
   `0x3ccab90`, `0x2ca4ea4`, `0x21ecc3c`, `0x3f313b0`. **NENHUM deles
   é nomeado**: o namespace de cada um (mscorlib, SDK Unity,
   código de jogo Assembly-CSharp ou tooling QA) não se recupera sem
   `metadata_methods.jsonl` (ver U1).
5. **`.cs` do dono — e por que a checagem (c) FALHA** —
   `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/QA/Level/LevelQAManager.cs`
   (5.115 bytes, 181 linhas, SHA
   `2d78fe0c836baa3ba9a47e0ec56257118fd7dd3ca0b4d4329cb7bb13c52d803b`):
   - Classe `public class LevelQAManager : MonoBehaviour` (linha 3),
     namespace `PWC.QA.Level` (linha 1).
   - Máquina `private sealed class <Init>d__7 : IEnumerator<Object>,
     IEnumerator, IDisposable` (linhas 56–97). Campos com offsets
     recuperados: `<>1__state` int 0x10, `<>2__current` object 0x18,
     `<>4__this` LevelQAManager 0x20, `<>8__1` closure 0x28,
     `<itemsPrefabs>5__2` **List<PDPrefab>** 0x30, `<babiesIds>5__3`
     List<Int32> 0x38, `<ids>5__4` List<Int32> 0x40,
     `<bounds>5__5` **Bounds** 0x48, `<charactersCount>5__6` int 0x60,
     `<charactersPositions>5__7`
     **Dictionary<LevelCharacter, Vector2>** 0x68,
     `<nextItemIndex>5__8` int 0x70, `<i>5__9` int 0x74,
     `<>7__wrap9` **Enumerator<LevelCharacter>** 0x78,
     `<character>5__11` **LevelCharacter** 0x90. `MoveNext()`
     (linha 90) vazio; `<>m__Finally1()` (linha 88) vazio; ctor
     (linha 86) com `[DebuggerHidden]`, vazio.
   - Closures do Init: `<>c` com lambdas `Action<LevelCharacter>`,
     `Action<LevelItem>`, `Func<Int32,Boolean>` (linhas 18–24);
     `<>c__DisplayClass7_0` com `passedTypes` HashSet<Type>,
     `characters` List<LevelCharacter>, `indexes`
     Dictionary<LevelCharacter,Int32> e métodos `<Init>b__2(PDPrefab)`,
     `<Init>b__6(LevelCharacter)`, `<Init>g__PlayAnimations|3()`,
     `<Init>g__RunOnCharacters|4(Action<LevelCharacter>)`
     (linhas 30–45); `<Init>g__CallSpawnDuringGameplayIfPossible|7_8`
     (linha 158).
   - Métodos do dono: `Awake()` (160), `get_Instance()` (163),
     `Init()` com `[IteratorStateMachine]` (166), `OnDestroy()` (168),
     `Start()` com `[IteratorStateMachine]` (174, máquina-irmã
     02001389, fora desta tarefa), `SwitchHands(LevelCharacter)`
     (176), `TryPutInHand(LevelCharacter, LevelItem, AvatarHandType)`
     (178). Nenhum `StartCoroutine` visível no arquivo (corpos vazios).
   - **O estado da máquina É estado de sistema de jogo** — ela
     manipula personagens, itens, prefabs, bounds e mãos do nível
     vivo, e suas closures tocam animações, percorrem personagens e
     spawnam durante o gameplay. Não é um harness isolado: é tooling
     QA que opera SOBRE o jogo.

## A checagem central (dependência requerida oculta)

- (a) Callees alcançam código de jogo? **NÃO RESPONDÍVEL.** 0 alvos
  nomeados no censo; 259 call sites fora do conjunto alcançável, 72
  alvos distintos sem nome; 8 sondados, nenhum nomeado. Nenhum alvo
  foi identificado como código de jogo — e nenhum foi identificado
  como NÃO sendo.
- (b) Acionada por código de jogo ou só pelo harness/QA? **Não
  separável.** `Init()` é coroutine privada com `[IteratorStateMachine]`;
  nenhum `StartCoroutine` visível no arquivo; o acionamento provável
  é o lifecycle Unity (`Awake`/`Start`) — mas a máquina opera sobre
  o nível vivo, então "só harness" não a separa do jogo.
- (c) Tipos/campos compartilhados com sistemas de jogo? **SIM —
  PROVADO pelo `.cs`** (ver item 5). É o ponto que derruba o veredito:
  a exclusão esconderia o acoplamento com LevelCharacter, LevelItem,
  PDPrefab, Bounds e AvatarHandType.
- (d) O motivo registrado bate com bytes + `.cs`? **Só
  nominalmente.** O namespace é `PWC.QA.Level`, então o rótulo "QA"
  cabe no diretório — mas o trabalho da máquina (dirigir personagens/
  itens/spawn/mãos do nível) é comportamento de jogo, e os bytes não
  mostram fronteira QA-only.

## Divergências encontradas

- **D1** — spec desatualizada sobre `libil2cpp.so` (mesma dos filhos
  1–4: 404 no caminho antigo; o arquivo está em `il2cpp_in/libil2cpp.so`).
- **D2** — `bytes: 7232` da spec é `inspection.bytes`, não o tamanho
  do JSON do censo (51.448 bytes). Sem contradição.
- **D3** — o censo omite o corpo inteiro do switch (1307 instruções,
  176 BL + 7 BLR) e os blocos de landing-pad (266 instruções, 76 BL),
  com `unknown_control: 0`. O veredito gira sobre esse buraco: a
  exclusão não pode ser verificada a partir das 235 instruções medidas.

## file_offset (0 alvos com metadados — caso especial)

Este filho tem **0 `metadata_targets`**, então o delta NÃO pode ser
re-derivado do próprio censo. Usa-se o delta do lote, `0x4000`,
verificado nos 4 irmãos (020000dc 10/10, 020000dd 26/26, 020000de 8/8,
020000df 9/9 alvos) e nos program headers do `.so` — sinalizado
explicitamente no `result.json` (campo `file_offset_derivation`).
MoveNext vaddr `0x21ed1b8` → file_offset `0x21e91b8`. Em `calls[]`,
os 64 sites usam file_offset `0x1b846e8` (alvo `0x1b886e8` − `0x4000`,
derivado, marcado). O inventário de calls fora do censo usa o mesmo
delta derivado, marcado por entrada.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — identidade dos 72 alvos sem nome nos corpos dos casos (e
  dos 7 alvos de delegate por trás dos BLR). Resolve com re-censo
  seguindo o `br x10`, ou `metadata_methods.jsonl` + `global-metadata.dat`.
- **U2** — quão fundo vai a dependência com sistemas de jogo
  (quais sistemas de nível/personagem/item/spawn/animação os 10
  estados acionam).
- **U3** — stubs PLT, `0x1c4d150`, `0x1914dc0`/`0x1916ddc`.
- **U4** — por que o censo omite os corpos do switch e os blocos de
  landing-pad; o que cada um dos 10 estados faz.
- **U5 — dependências T022/T023/T024/T025**: todas `pending`.
- **U6** — todo o comportamento de lifecycle (não certificado),
  incluindo `<>m__Finally1()`.
- **U7** — entrada/factory/ctor (quem inicia o `Init`, e se o QA
  manager roda no jogo distribuído).
- **U8** — fronteira QA/jogo (o manager roda no jogo ou só em build
  de QA?).
- **U9** — cobertura global (1 de 449 máquinas).

## O que resolveria este filho

1. Re-censo do MoveNext seguindo o branch indireto (`br x10` em
   `0x21ed530`), para que os corpos dos 10 casos entrem no conjunto
   alcançável com `metadata_targets` — ou nomeação direta dos 72
   alvos via `metadata_methods.jsonl` (PC/Drive do usuário).
2. Com o grafo de calls nomeado: re-checar (a) — algum alvo é código
   de jogo Assembly-CSharp/PWC? — e (c) — o acoplamento com
   LevelCharacter/LevelItem/PDPrefab é só leitura de dados ou
   dependência exigida da reimplementação?
3. Evidência de build/uso do `LevelQAManager` (referências em cena,
   flags QA-only, observação em runtime) para a fronteira de U8.
4. Revisão independente deste registro parcial, e depois do futuro
   veredito revisado, antes que o filho possa ser marcado como done.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este
  registro **ainda não passou por revisão independente**.
- O aceite do pai **não** está atendido por este registro: ele revê
  a exclusão (e a reprova), não certifica lifecycle.
- Este é o único partial do lote 20 deste trabalhador — e é
  deliberado: aceitar a exclusão aqui exigiria ignorar o buraco de
  cobertura do censo (D3) e os tipos de jogo no `.cs` (U2). O
  revisor deve pesar sobretudo D3/U4 (o corpo não censado) e U2
  (acoplamento com sistemas de jogo). Se o re-censo nomear os 72
  alvos como SDK/mscorlib apenas, o veredito pode virar accept; se
  algum for código de jogo, a exclusão precisa ser re-escopada.
