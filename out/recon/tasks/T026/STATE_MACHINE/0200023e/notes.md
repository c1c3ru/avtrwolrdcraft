# Notas — T026/STATE_MACHINE/0200023e (sub-lote 15 do lote 4, T026)

Máquina: `<Start>d__3`, typedef 572, token `0x0200023e`,
dono `PazuCore.OpenConnectDevicesButton`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1076 bytes, SHA `9417856d1809de568f2fec26a92e8e85019650c999c7aa43da5a222b2c84bddb`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **269/269 endereços alcançáveis, 45/45 calls, arestas taken idênticas (39/39)**, RET 1/1, ao `census.json` (SHA `774194fa25569ab4506bd5c4dc2293726cc8e03c07825101200f861c1ad3bb7b`). Janela `0x1cb286c..0x1cb2ca0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`.

2. **Tabela de transições T0–T10** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1cb2900`, `cmp #1` → estado 1 (`0x1cb29b4`), `cbnz -> 0x1cb29d4` (qualquer outro estado → `false`). Guarda lazy-init de 9 classes antes do despacho (`0x1cb2894..0x1cb28f4`, flag byte `[x20,#0xd8a]`).

   - Estado 0 (`0x1cb2914`): `state=-1`; `localPosition += _animateInOffset` (x/y de `+0x20/+0x24`, z inalterado) via `set_localPosition`; `object[8]` alocado e preenchido como 4 pares chave/valor para `iTween.Hash` — `[0]` string do slot `[0x41af000+0xf08]`, `[1]` Vector3 boxeado (`localPosition - _animateInOffset`), `[2]` string do slot `[0x41ae000+0x38]`, `[3]` float `0.25f`, `[4]` string do slot `[0x41ae000+0x78]`, `[5]` float `0.5f`, `[6]` string do slot `[0x41af000+0xab8]`, `[7]` bool `true` — cada store com length check, type check (`0x1b88860`) e write barrier; `iTween.Hash` em `0x1cb2c4c`, `iTween.MoveTo(gameObject, hash, null)` em `0x1cb2c5c`; `Current = null`, `state=1`, `return true`.

   - Estado 1 (`0x1cb29b4`): `state=-1`; `_canvasGroup.alpha = 1.0f` (`set_alpha`, `0x1cb29d0`); `return false`. A máquina completa no frame seguinte, independente de a animação iTween ter terminado.

   - Sumidouros: 8 sites de bounds → `BL 0x1b88988` em `0x1cb2c8c`; 6 `cbz` → `BL 0x1b88980` em `0x1cb2c90` (mais o fallthrough do sumidouro de bounds); 8 `cbz` após type checks → `BL 0x1b889a4` em `0x1cb2c94` (mais o fallthrough do sumidouro de null); cadeia `mov x1,xzr; BL 0x1b8884c` em `0x1cb2c98/0x1cb2c9c` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 25–39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__3` nas linhas 6–41 (3 campos: `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20), dono com `_animateInOffset` +0x20 e `_canvasGroup` +0x28 (linhas 44–45), factory `Start` nas linhas 53–54 com `[IteratorStateMachine]`. Não há closure nem `WaitUntil` nesta máquina: o único yield é `yield return null`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 269 instr. (censo), 1076 B, arestas, 45 calls (censo) | `census.json` + `census.bin` | `774194fa…` / `9417856d…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `_evidence.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `7be6fc0c…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada da main) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-15.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

Observações (não são divergências): o Vector3 de `get_localPosition`/`set_localPosition` segue a convenção HFA do AAPCS64 (x em `v0.s[0]`, y em `v1.s[0]`, z em `v2.s[0]` — confirmado pelo `mov v0.s[1], v1.s[0]` em `0x1cb2a1c` antes do `fsub`); os 9 slots estáticos do lazy-init são reutilizados como classes de boxing, classe do array, fontes das strings do hash e classe do guarda do `Hash`; as 4 chaves do hash iTween não têm conteúdo em evidência — a leitura convencional (`position`/`time`/`delay`/`islocal`) casa com os tipos dos valores (Vector3, 0.25f, 0.5f, bool true) mas é presunção, não medida (U10).

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helpers 0x1b88988 (bounds), 0x1b88980 (null), 0x1b889a4 (cast) e 0x1b8884c (cadeia de fallthrough) — semântica exata nos caminhos de falha desta máquina.

- **U2** — A identidade das 9 classes inicializadas por 0x1b886e8 e das 4 strings-chave do hash (slots `[0x41af000+0xf08]`, `[0x41ae000+0x38]`, `[0x41ae000+0x78]`, `[0x41af000+0xab8]`) — o conteúdo das strings não está em evidência. Não há alvo sem metadados além dos helpers nesta janela.

- **U3** — Semântica do scheduler Unity para `yield return null` e StartCoroutine — duração, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (get_transform/get_gameObject, get_localPosition/set_localPosition, set_alpha, iTween.Hash, iTween.MoveTo); em particular o que o iTween faz com o hash (curva, delay, islocal) e se MoveTo valida seus argumentos.

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b887cc (array alloc), 0x1b88860 (array-store type check), 0x1b88864 (boxing), 0x1b88694 (write barrier), 0x1b8885c (guarda antes do iTween.Hash), 0x1b8884c (cadeia de fallthrough).

- **U7** — Efeito de Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Dispose NÃO pode ser afirmado como noop aqui. Se o host for destruído durante a espera, o tween continua no relógio do iTween e `_canvasGroup.alpha` fica como estava.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se limpar), o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (blocker do aceite do pai); T025 parcial (blocker do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência exigida está oculta ou fabricada: o que T022–T025 certificarem (helpers, generics, contratos de scheduler) está fora deste recorte.

- **U10** — Identidades estáticas e significados de literais: o conteúdo das 4 strings-chave do hash, se 0.25f é o tempo do tween e 0.5f o delay, e se o bool true significa islocal.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
