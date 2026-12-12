# Notas — T026/STATE_MACHINE/020014a2 (filho 3/20 do sub-lote 8)

Máquina: `<EnterRamp>d__63`, typedef 5280, token `0x020014a2`,
dono `PWC.Level.LevelSkateboardItemHandlerBase`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (29.702 bytes, SHA
     `adb8fc99f6294ae078caef553ed0a946697960db49b6983db46d86f550412b83`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (556 bytes, SHA
     `5365cc483422447fd72b089f77340221813369f55c446a807c1020d38a5f4c20`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (12.098 bytes, SHA
     `c641094fd1afe6f02ec3ba79b2186bbb724e4fe00cbca1568401fc22cdfa243d`) —
     mesmo arquivo dos filhos 020014a1 e 020014a3–020014a6 (mesmo dono).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `72fef9ec6aabcfbb822791d6657538f4d6341c984c9d4ce328058e5a36558fe5`).
   Cruzamento com o censo (ver `crosscheck.json`, SHA
   `aeebbde9a5ae35de4d1aa9f286639131cbc9ee430d2e7ad03bc5b68cb746952b`):
   **139/139 endereços alcançáveis, 15/15 calls, 12/12 taken edges
   idênticos**. Janela `0x2253aec..0x2253d18`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Guarda de lazy class-init na entrada (`0x2253b04–0x2253b30`, dois BLs
     `0x1b886e8` se a flag `[x20,#0x85e]` estiver limpa) — roda antes do
     despacho em todo MoveNext.
   - Despacho: `ldr state` em `0x2253b3c`, `cmp #1`, `b.eq 0x2253cf0`
     (estado 1), `cbnz -> 0x2253cf8` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x2253b58` antes de qualquer chamada; cadeia
     de nulls (`<>4__this`, `[<>4__this,#0x58]` ×2, `[<>4__this,#0x48]`) →
     helper `0x1b88980` (`0x2253d14`, última instrução do window).
   - **Achado medido — `enteringTime` sobrescrito:** o campo `+0x20`
     recebe o float em `[[<>4__this,#0x58],#0x9c]` (`str s0` em `0x2253b78`)
     antes de qualquer uso. O argumento da factory (default 0.1; os
     chamadores deste sub-lote passam o float em `0xb2fdfc`) **não tem
     efeito observável dentro deste window**: os três usos (tempo do
     `LeanTween.rotate`, tempo do `LeanTween.move`, duração do
     `WaitForSeconds`) leem o valor sobrescrito.
   - `SetFlipped` condicional: só se `(double)enteringTime` for
     ordenado-maior que o double em `0xb302a0` (`fcmp`/`b.le` em
     `0x2253b7c/0x2253b80`); NaN pula o `SetFlipped` (B.LE tomado no
     unordered: N!=V).
   - `GetAngleAndClosestPointOfRamp` (`0x2253bb4`, `position +0x30`,
     ângulo/ponto-mais-próximo por endereço); `get_gameObject`;
     `LeanTween.rotate` (`0x2253c44`, ângulo×(s1,s2,s3) e `enteringTime` em
     v0–v3); `LeanTween.move` (`0x2253cac`, destino = ponto-mais-próximo +
     staticDir × `[<>4__this,#0x40]`, tempo `enteringTime`); `WaitForSeconds`
     (`enteringTime`) alocado (`0x2253cc0`) e construído (`0x2253cd0`).
   - Yield: `Current = WaitForSeconds` (`0x2253cd8`), write barrier,
     `state=1`, `return true`. Estado 1: `state=-1`, `return false`
     imediato — máquina de **um único yield**.
   - Segundo helper: `w9==0` em `0x2253c24` → `BL 0x1b8885c` (`0x2253c28`),
     antes do `LeanTween.rotate` — endereço **distinto** do helper de null
     (`0x1b88980`) e do helper de Reset do piloto (`0x1b8884c`, 0x10 bytes
     de distância); não confundidos (U12).
4. **Cpp2IL** — `LevelSkateboardItemHandlerBase.cs` (12.098 bytes, SHA
   `c641094f…`): classe `d__63` nas linhas 45–81 (5 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `enteringTime` float `+0x20`,
   `<>4__this` `+0x28`, `position` Vector2 `+0x30`); `get_Current` com
   `Length: 8` (linhas 56 e 62, só hint); factory
   `EnterRamp(Vector2 position, float enteringTime = 0,1)` com
   `[IteratorStateMachine]` (linhas 338–339).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 139 instr., 556 B, arestas, 15 calls | `census.json` + `.bin` | `adb8fc99…` / `5365cc48…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `72fef9ec…` (capstone 5.0.7) |
| Cross-check 139/139, 15/15, 12/12 | `crosscheck.json` | `aeebbde9…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `c641094f…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b886e8/0x1b88694/0x1b88970 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente. Duas
anomalias registradas (não são divergências contra o censo — são limites do
metadado):
- O metadado do censo para `GetAngleAndClosestPointOfRamp` registra
  `parameter_count` 3, mas o desassembly prepara x0 (this) + v0 (position) +
  x1 (&ângulo) + x2 (&ponto) + x3=0 — um registrador de argumento a mais
  que a contagem. O metadado foi copiado verbatim; o que vale é o setup de
  registradores medido.
- O mapeamento exato dos registradores v0–v3 nas chamadas
  `LeanTween.rotate`/`move` para as assinaturas dos callees não foi
  resolvido (U4); em particular, a lane 2 de v0 no `move` (z, se o callee
  ler um Vector3) **não é escrita** neste window.
- **Fix-up 2026-12-11 (revisão independente, `review_sub-batch-8.json`):**
  a revisão encontrou 3 registros de alvo de call com token/mdi sem
  proveniência, que contradiziam o `metadata_targets` do censo para o
  mesmo vaddr/file_offset/nome — `SetFlipped` (`0x06008338`/33607, pc 3),
  `LeanTween.rotate` (`0x060030b5`/12468) e `LeanTween.move`
  (`0x0600309e`/12445). Os 3 foram corrigidos para o censo verbatim
  (`0x060082e5`/33508, pc 2; `0x06000257`/598, pc 3; `0x06000243`/578,
  pc 3). A tensão registrador-vs-pc do `SetFlipped` é real e foi re-medida
  no fix-up (capstone 5.0.7 sobre o `.bin`: `ldr x0,[x20,#0x48]` em
  `0x2253b84`, `mov w1,wzr` em `0x2253b8c`, `mov w2,wzr` em `0x2253b90`,
  `mov x3,xzr` em `0x2253b94`, `bl` em `0x2253b98` — x0=this + w1/w2/x3
  contra pc=2 do censo); a frase original do crosscheck ("SetFlipped
  fits: … = 3 parameters") estava errada e foi corrigida — o metadado foi
  copiado verbatim e a tensão registrada como anomalia em U4 e no
  crosscheck, no mesmo padrão do `GetAngleAndClosestPointOfRamp`. Após o
  fix-up, `divergences: []` volta a ser verdadeiro: todo o `calls[]`
  confere com o censo (token/mdi/pc/vaddr/file_offset).

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (todos os null-checks). Mesmo endereço do
  piloto; última instrução do window.
- **U12** — helper `0x1b8885c` (caminho w9==0 antes do `LeanTween.rotate`).
  Endereço novo, distinto de U1 e do helper de Reset do piloto.
- **U2** — nomes/tipos dos campos de classes-base (`<>4__this+0x48/+0x58`,
  `rampa+0x9c`, `<>4__this+0x40`): só offsets medidos.
- **U3** — semântica do scheduler Unity (yield `WaitForSeconds`,
  StartCoroutine, execução dos tweens LeanTween, parada, destruição do host).
- **U4** — mapeamento de parâmetros e efeitos de
  `LeanTween.rotate`/`move`/`SetFlipped`; lane 2 de v0 no `move` não
  escrita.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b88694`, `0x1b886e8`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido; os tweens não são parados por nada neste window).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine além dos dois call sites irmãos.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do double em `0xb302a0` (limiar do `SetFlipped`).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, execução dos tweens, parada e destruição do host vivem fora deste
  recorte.
- Cross-check digno de nota: este é o `EnterRamp` chamado pelos filhos
  02001495 e 020014a1 — a revisão pode querer conferir os três contratos
  juntos, em especial o fato de `enteringTime` ser sobrescrito antes do uso
  (o float `0xb2fdfc` passado pelos chamadores não chega ao
  `WaitForSeconds`).
