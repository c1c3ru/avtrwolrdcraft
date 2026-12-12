# Notas — T026/STATE_MACHINE/02000454 (sub-lote 18 do lote 4, T026)

Máquina: `<GetAddressablesData>d__35`, typedef 1106, token `0x02000454`,
dono `PazuCore.PazuCoreAddressables.AddressablesManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (1100 bytes, SHA `53c8792a2e49faaade52299628ef89e375f63d7efa1eba25ab8f74e7fbaf2b4d`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt`. Cruzamento com o censo: **275/275 endereços alcançáveis, 50/50 calls, arestas taken idênticas (21/21)** ao `census.json` (SHA `1f12ddede0e7d8dedff274444b2a2b8a34de3c6163d1a564dcdf8d3d05aa557a`). Janela `0x1d28b1c..0x1d28f68`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Desassembly linear == conjunto alcançável (0 instruções fora do censo).

2. **Tabela de transições T0–T9** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1d28c14`, `cmp #1` → estado 1 (`0x1d28c78`), `cbnz -> 0x1d28f2c` (qualquer outro estado, incluindo -1 → `false`). Só existem os estados 0 e 1 nesta máquina. Guarda lazy-init de 17 classes antes do despacho (`0x1d28b48-0x1d28c08`).

   - Estado 0 (`0x1d28c28`): `state=-1`; aloca `<>c__DisplayClass35_0` em `<>8__1` (+0x28) e guarda `<>4__this` em `+0x18` da display class; segue para o caminho compartilhado (T4).

   - Estado 1 (`0x1d28c78`): `state=-1`; segue para o caminho compartilhado (T4), reutilizando a display class.

   - Caminho compartilhado (`0x1d28c80`): carrega o static do slot `0x41ae000+0xf98` e testa o byte em `[campo+0xb8]+0x20` — se zero → yield estado 1 (T7, `Current = null`). Senão: `op` (static `0x41b4000+0x70`) vai para `+0x10` da display class; `GetLanguageCodeAndCountryCode` preenche `languageCode`/`countryCode` (`+0x20`/`+0x28`); `DidLanguageOrCountryChange` decide se `SetLastModifiedData` roda.

   - Montagem do request (`0x1d28d34`): `GetFeaturesParams` (x21) e `GetLastModifiedData` (x22); aloca o objeto de request; sete chamadas ao helper não identificado `0x28f9d64` adicionam os parâmetros: int 18 boxeado (`ADDRESSABLES_VERSION`, linha 122 do .cs), lastModified, language, country, `Screen.get_width` boxeado, `Screen.get_height` boxeado, features. As chaves são slots estáticos cujo conteúdo é desconhecido (U10).

   - Envio (`0x1d28ea0`): aloca e constrói o objeto de callback a partir de `<>8__1` (helper `0x28802a0`); `PazuCloudManager.SendOperation(manager, op, request, callback, 1, 0)` em `0x1d28f28`; `return false` — a máquina termina nesta chamada; a resposta chega depois pelos callbacks `b__0`/`b__1` da display class (linhas 33/35, corpos não medidos).

   - Yield estado 1 (`0x1d28f34`): `Current = null`, `state=1`, `return true` — um frame por chamada enquanto o byte de prontidão segurar zero.

   - Sumidouro: 10 `cbz` → `BL 0x1b88980` em `0x1d28f64` (depois do `ret`); efeitos desconhecidos (U1). NÃO há sumidouro de bounds nesta máquina.

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs, linhas 102–116; getters com hint `//Length: 8` nas linhas 92/98 — hint, não corpo medido). Esta máquina não tem `<>m__Finally1`.

3. **Cpp2IL** — `owner.cs` (re-verificado; mesmo arquivo do filho 02000453, SHA `106afdc4…`): classe `d__35` nas linhas 82–117 (4 campos: `<>4__this` +0x20, `<>8__1` +0x28), display class `<>c__DisplayClass35_0` nas linhas 23–37 (`op` +0x10, `<>4__this` +0x18, `languageCode` +0x20, `countryCode` +0x28, `<>9__1` +0x30; `b__0` linha 33, `b__1` linha 35), factory `GetAddressablesData` nas linhas 238–239 com `[IteratorStateMachine]`.

4. **Fila (rev 2124, cópia local verificada)** — registro do filho lido em `batch-04/tasks_base.json`: estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 275 instr. (censo), 1100 B, arestas, 50 calls (censo) | `census.json` + `census.bin` | `1f12dded…` / `53c8792a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | ver `claim.json` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `106afdc4…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-04/tasks_base.json` (rev 2124, cópia local verificada) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-18.json` | `faae0ca2…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 (null-failure sink) — semântica exata nos caminhos de nulo desta máquina.

- **U2** — Alvos de chamada sem metadados (0x28f9d64 ×7, 0x1b88864 ×3, 0x28f8fa8, 0x28802a0), o guard helper 0x1b8885c e as identidades das 19 classes inicializadas por 0x1b886e8.

- **U3** — Semântica do scheduler Unity (`yield return null`, StartCoroutine) — duração de frame, ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees gerenciados (GetLanguageCodeAndCountryCode, DidLanguageOrCountryChange, SetLastModifiedData, GetFeaturesParams, GetLastModifiedData, SendOperation) e dos callbacks de resposta `b__0`/`b__1`; em particular o que o SendOperation faz com o callback, quando a resposta chega e se há retry.

- **U5** — Regiões de exceção completas e corpos completos; nenhuma tabela de exceção foi recuperada e a janela termina no próximo início de metadados.

- **U6** — Internos dos helpers: 0x1b886e8 (lazy class init), 0x1b88970 (alocação), 0x1b88694 (write barrier), 0x1b88864 (box helper).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como um único RET aqui.

- **U8** — Estrutura interna da factory, .ctor, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que o Dispose limpa, o que get_Current retorna, se Reset lança, e como a coroutine é iniciada (call site de StartCoroutine, comportamento com host nulo).

- **U9** — Dependências T022, T023, T024, T025 — a certificação final desta máquina depende delas, e este trabalho delimitado NÃO espera a conclusão delas. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (bloqueador do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas e significados de campos: qual static o slot `0x41ae000+0xf98` guarda e o que significa seu byte `[campo+0xb8]+0x20`, o que dizem as sete chaves de parâmetros, e o que é o objeto de callback construído por 0x28802a0.

- **U11** — Cobertura global async/event/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
