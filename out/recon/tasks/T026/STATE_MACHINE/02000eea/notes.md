# Notas — T026/STATE_MACHINE/02000eea (sub-lote 10 do lote 2, T026)

Máquina: `<ListenOnlyToUI>d__7`, typedef 3816, token `0x02000eea`,
dono `PWC.GameUIElement`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (160 bytes, SHA `ca848e3d36c976dff3aa8a267459826c927c069a4bf8aae60565c6861cefa4bc`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado comparado com `move-next.asm.txt` (SHA `45e5265ff1eab31fbbb40cce4a77886411fd0f77b0ae0a462440810c27c70449`): **40/40 linhas de instrução idênticas**, sem necessidade de regenerar. Cruzamento com o censo: **40/40 endereços alcançáveis, 5/5 calls, 8/8 taken edges idênticos** ao `census.json` (SHA `77ac894d20fe16e387b5eff2d994712064d6e1fe453eb2d6faabd237f7ce7578`). Janela `0x2076e30..0x2076ed0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Não há jump table nem `br` indireto: o censo está completo para esta janela (`unknown_control` vazio).

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho (`0x2076e38`–`0x2076e4c`): `ldr state` em `0x2076e38`, `ldr <>4__this` em `0x2076e3c`, `cmp #1` → estado 1 (`0x2076e70`), `cbnz -> 0x2076ea4` (qualquer outro estado → `false`).

   - Estado 0 (`0x2076e50`): `state=-1` em `0x2076e54` **antes** de qualquer chamada/escrita; `cbz <>4__this` em `0x2076e58` → sumidouro de nulo (T6); `_didDisableNonUIGameInteraction = true` (`strb`, `0x2076e64`, +0x20 do `<>4__this`); `EnableNonUIGameInteraction(false)` em `0x2076e68`; `b` para a checagem compartilhada (`0x2076e78`).

   - Estado 1 (`0x2076e70`): `state=-1` em `0x2076e74` e cai direto na checagem compartilhada — o disable do estado 0 **não** se repete.

   - Checagem compartilhada + yield (`0x2076e78`): `GetMouseButton(0)` em `0x2076e80`; `tbz` em `0x2076e84` → não-pressionado (`0x2076eac`). Pressionado: `Current = null` (`str xzr` pré-indexado, `0x2076e88`, x19 avança para &Current), write barrier em `0x2076e94`, `state = 1` via `stur w0, [x19, #-8]` em `0x2076e9c` (x19−8 = +0x10 = state), `return true` — isto é `yield return null`, um frame por chamada de MoveNext enquanto o botão ficar pressionado.

   - Não-pressionado (`0x2076eac`): `cbz <>4__this` → sumidouro (T6); `EnableNonUIGameInteraction(true)` em `0x2076eb4`; `_didDisableNonUIGameInteraction = false` em `0x2076ebc` **depois** da chamada retornar; `return false` (término). `Current` nunca é limpo no término.

   - Outros estados (T5): qualquer estado exceto 0/1 (incl. −1, já terminado) → `return false` sem escrita e sem chamada.

   - Sumidouro de nulo (T6): 2 `cbz` convergem para `BL 0x1b88980` em `0x2076ecc` (última instrução da janela); fallthrough para `0x2076ed0` (próximo início de metadados) fora da janela; efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 15, 21, 25, 30, 33, 36, 39; getters com hint `//Length: 8` nas linhas 15/21 — hint, não corpo medido). Dispose **não** pode ser afirmado como noop.

3. **Cpp2IL** — `owner.cs` (1937 bytes, SHA `4055312519eda6df017fabf92a734ea99b02748b6b798bbc583801aab393a76a`, re-verificado): classe `d__7` nas linhas 6–41 (3 campos), factory `ListenOnlyToUI` nas linhas 62–63 com `[IteratorStateMachine]`, `EnableNonUIGameInteraction(bool)` na linha 57, flag `_didDisableNonUIGameInteraction` na linha 45 (offset 0x20), `OnDisable`/`OnPointerDown` nas linhas 65/67 (só assinaturas).

4. **Fila (cópia local rev 2087)** — registro do filho lido em `batch-02/inputs/tasks_rev2087.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`, igual ao HEAD base): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — nenhum arquivo de scheduler foi lido nesta rodada; a identidade do wrapper StartCoroutine **deste** filho não foi medida (U8).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 40 instr., 160 B, arestas, 5 calls | `census.json` + `census.bin` | `77ac894d…` / `ca848e3d…` |
| Desassembly MoveNext (verificado nesta rodada) | `move-next.asm.txt` | `45e5265f…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `40553125…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-02/inputs/tasks_rev2087.json` (rev 2087) | `dd1564be…` |
| Aceite do filho / escopo do lote 2 | `t026_proposed_tasks.json` | `60d8cd7a…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Uma, só de metadado: `_evidence.json` registra `disassembly.asm_bytes` como 1464, mas `move-next.asm.txt` tem 1468 bytes. Conteúdo **não** divergente — o SHA do arquivo (`45e5265f…`) confere exatamente, e o re-desassembly independente com capstone 5.0.7 reproduz as 40 linhas verbatim. O valor 1464 é um contador desatualizado no metadado de evidência. Censo == desassembly em endereços, calls e arestas (a única diferença de representação é a aresta RET em `0x2076ec8`, contada pelo censo e não como branch pelo desassembly); offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — semântica exata nos caminhos de nulo (`<>4__this` nulo no estado 0 e no caminho não-pressionado): lança, retorna ou nunca retorna?
- **U2** — Helper 0x1b88694 — internos da write barrier do store de Current.
- **U3** — Corpo de `EnableNonUIGameInteraction` — o que "non-UI game interaction" é, o que ligar/desligar faz, se pode lançar; e se a flag é lida em outro lugar (ex.: OnDisable).
- **U4** — Semântica do scheduler Unity para `yield return null` (um frame): ordem de retomada, pausa/timescale, destruição do host, StopCoroutine — não observados.
- **U5** — `GetMouseButton(0)` — identidade do botão 0 (esquerdo pela API Unity, externo, não medido) e o propósito do `mov x1, xzr` em `0x2076e7c`.
- **U6** — Regiões de exceção completas e corpos completos (só MoveNext medido, e só dentro da janela de inspeção).
- **U7** — Efeito de Dispose, valor de get_Current, comportamento de Reset e do .ctor — não medidos além de nomes/assinaturas.
- **U8** — Fronteira factory/start — onde `ListenOnlyToUI` é iniciada (call site StartCoroutine, host), quando inicia, e se o estado 0 após construção é como presumido; a função de início sozinha não certifica a coroutine.
- **U9** — Dependências T022, T023, T024, T025 — a certificação final depende delas; este recorte não espera a conclusão delas. T024 não reconciliado, T025 parcial (blockers do aceite do pai); T022/T023 não examinados nesta rodada.
- **U10** — Cobertura global — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 closure candidates.
- **U11** — Relação com OnDisable/OnPointerDown — se `ListenOnlyToUI` é iniciada em OnPointerDown ou parada em OnDisable, e se a flag é lida em outro lugar — fora desta janela.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset **não foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).

## Gate de aceite do pai

Gate de aceite do pai: 449 filhos, 1 ready; bloqueios T024, T025, child-acceptance, universe, events-callbacks, semantic-gaps; `can_close_t026=false`.
