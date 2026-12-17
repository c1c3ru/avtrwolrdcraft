# Notas — T026/STATE_MACHINE/02000199 (sub-lote 14, grupo A, lote 4 do T026)

Máquina: `<Init>d__19`, typedef 407, token `0x02000199`,
dono `PazuCore.FullGamePackButton`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (17.361 bytes, SHA
     `ea3416272e56d6aebfbfdffeb32781617f0ac6f09d81420f22b84ecde3f89305`) —
     confere com a spec em `specs_sub-batch-14.json`.
   - `census.bin` (1.828 bytes, SHA
     `4785e2582f445cccadf99d995d2ffa6c34585b2495f290fcd7bbb20a6f61afb3`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (3.146 bytes, SHA
     `ddf71096eccaac70ff173186544e1a0effa71ae386125366e89930507e363ca5`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `0154e0567ace65b59d0b25f3be0286a657e59d5ada8515db39c51f3a9dc24216`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `fbaca506aff7044d8ea5b935e941b19b4344af032d297a867ce5a2d25ec598f5`): **78/78 endereços alcançáveis, 17/17 calls,
   3/3 taken edges idênticos** no conjunto alcançável do censo. Janela
   `0x23d2a9c..0x23d31c0`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **O censo é INCOMPLETO para este filho (achado principal).** O conjunto
   alcançável do censo tem só 78 instruções numa janela de 1.828 bytes
   porque o censo não conseguiu seguir o `br x10` indireto (jump table) em
   `0x23d2bb4` — a aresta desse site tem `target: null, inside: false`. O
   desassembly linear independente do mesmo `.bin` verificado encontra
   **457 instruções**: as 379 além do conjunto do censo são os 4 corpos de
   `case` do switch (estados 0..3) mais a continuação compartilhada, código
   real (não dados): stores de `state=-1` na entrada, 3 stores de `Current`
   com write barrier, 3 saídas de yield (próximos estados 1, 2, 3) e saídas
   de conclusão. Os 55 BL/BLR adicionais estão no `crosscheck.json`
   (`calls_only_disasm`).
4. **Despacho certificado (recorte):** guarda lazy-init com 17 BLs
   `0x1b886e8` (flag em `[x20,#0x798]`, `x20 = adrp 0x44fe000`); `cmp w8,#3; b.hi 0x23d2e18` —
   estado fora de 0..3 (incluindo -1, unsigned) retorna `false`; estado em
   0..3 vai para a jump table em `0xb56a1b` (4 entradas byte, base
   `0x23d2bb8`, `br x10`). Caudas de yield: estado 1 em `0x23d2ce0–0x23d2cf8`
   (Current = objeto de `BL 0x3cd1334`), estado 2 em `0x23d317c–0x23d3194`
   (Current = null), estado 3 em `0x23d2dfc–0x23d2e14` (Current =
   WaitForSeconds 0.25). Epílogo e `ret` em `0x23d31a8`. Sumidouros de
   falha em `0x23d31ac` (null, `BL 0x1b88980`), `0x23d31b0` (bounds,
   `BL 0x1b88988`), `0x23d31b4` (cast, `BL 0x1b889a4`) e o stub final
   `0x23d31b8/0x23d31bc` (`BL 0x1b8884c`).
5. **Corpos de case SEM atribuição de estado (U13 — lacuna principal).**
   Os 4 corpos estão em `unassigned_case_bodies` no `result.json`, com
   conteúdo e saídas medidos, mas NENHUM número de estado é atribuído a
   nenhum corpo: a tabela em `0xb56a1b` vive em `libil2cpp.so` (ausente
   localmente). O corpo A (`0x23d2bb8`) pode cair na junção compartilhada
   do corpo B (`0x23d2d04`), logo a ordem linear NÃO pode ser a ordem dos
   estados — não se deve assumir. Um revisor com os bytes da tabela resolve
   U13 por `target = 0x23d2bb8 + (table[state] << 2)`.
6. **Cpp2IL** — `FullGamePackButton.cs` (3.146 bytes, SHA `ddf71096…`):
   classe `d__19` nas linhas 20–55 (4 campos: `<>1__state` `+0x10`,
   `<>2__current` `+0x18`, `<>4__this` `+0x20`, `<isSubscriptionMode>5__2`
   `+0x28`); `get_Current` com `Length: 8` (linhas 30 e 36, só hint); ctor
   linha 40; `MoveNext` linha 42; `get_Current` linhas 45 e 48; `Reset`
   linha 51; `Dispose` linha 54; factory `Init()` com
   `[IteratorStateMachine]` (linhas 103–104); display class `<>c` linhas
   6–18 (`<Init>b__19_0` linha 15, `Func<Boolean> <>9__19_0` linha 9).
   Campos do dono acessados no MoveNext, com nomes confirmados no mesmo
   arquivo: `_animateInOffset` `+0x20` (linha 61), `_text` `+0x28` (linha
   63), `_subscriptionContent` `+0x58` (linha 75), `_fullversionContent`
   `+0x60` (linha 77), `_canvasGroup` `+0x80` (linha 83).
7. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. Factory/ctor/Dispose/Current/Reset são registrados
   como **não medidos** (só assinaturas no `.cs`), não assumidos a partir
   do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 78 instr. alcançáveis, 1828 B, 17 calls | `census.json` + `.bin` | `ea341627…` / `4785e258…` |
| Desassembly MoveNext (esta rodada, 457 instr.) | `move-next.asm.txt` | `0154e056…` (capstone 5.0.7) |
| Cross-check 78/78, 17/17, 3/3 (+379 instr. fora do censo) | `crosscheck.json` | `fbaca506…` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `ddf71096…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, main HEAD `91983211`) | `40c16953…` |
| Aceite do filho / escopo do sub-lote 14 | `specs_sub-batch-14.json` | `0c721ad7…` |
| Formato do contrato parcial (modelo) | `batch-01/sub-batch-8/020014a6/result.json` | `8b0abc5d…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Índice do censo de fluxo (02000199) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente no seu
conjunto alcançável. A novidade é a **incompletude do censo** (78 de 457
instruções): não é divergência de conteúdo, é limite do extrator de fluxo
diante do `br` indireto — registrado aqui como achado, não como erro do
censo.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U15)

- **U1** — helpers `0x1b88980` (null), `0x1b88988` (bounds), `0x1b889a4` (cast) e `0x1b8884c` (stub final).
- **U2** — nomes/tipos dos objetos das cadeias estáticas lidas nos corpos A e B (`[x8,#0x24]`, `[x8,#0x88]`).
- **U3** — semântica do scheduler Unity (yield null / WaitForSeconds, StartCoroutine, parada, destruição do host).
- **U4** — corpos dos callees dos corpos de case (`0x3ccad98`, `0x24f0700`, `0x3f02bd4`, `0x2573f38`, `0x3f21b18`, `blr` em `0x23d2e9c`, `0x2b2b114`, `0x3cd1334`, `0x1e8e244`, `0x1e91c38`, `<Init>b__19_0`); em particular o que é o objeto do yield de estado 1.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88970`, `0x1b88694`, `0x1b8885c`, `0x1b887cc`, `0x1b88860`, `0x1b88864`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025 parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valores/significados dos literais float (1.0f, 0.25f, 0.5f) e dos 8 slots do array.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449 máquinas.
- **U12** — helper `0x1b8885c` (guarda `w9==0`).
- **U13 — MAPEAMENTO ESTADO→CORPO NÃO RESOLVIDO** (lacuna principal): a jump table em `0xb56a1b` está em `libil2cpp.so` (ausente). Nenhuma transição por estado é certificada neste contrato.
- **U14** — identidades dos callees dos corpos de case não estão neste censo (10 alvos brutos não resolvidos; o resto resolvido por cross-reference aos irmãos).
- **U15** — se `0x23d2e30/0x23d2e38` também é alvo da jump table; alcançabilidade exata das caudas compartilhadas por estado (depende de U13).

## Ressalvas para a revisão

- **CONTRATO PARCIAL.** Não marque este filho `done` com base neste contrato sozinho: um revisor com os bytes de `libil2cpp.so` precisa resolver U13 primeiro (ler as 4 entradas byte em `0xb56a1b`).
- Não há contrato anterior nem revisão independente registrada para este filho. As adições desta rodada **ainda não passaram por revisão independente**.
- A função de início sozinha **não** certifica a coroutine: agendamento, espera, parada e destruição do host vivem fora deste recorte.
- Gate mecânico pré-entrega rodado nesta rodada (ver `gate.py`): endereços citados conferidos contra o desassembly, linhas `.cs` conferidas como declarações, taken estrito 3/3 vs RET 1, ids U<n> únicos, metadados do censo verbatim.
