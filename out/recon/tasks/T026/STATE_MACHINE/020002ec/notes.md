# Notas — T026/STATE_MACHINE/020002ec (sub-lote 16 do lote 4, T026)

Máquina: `<WaitForKeychainReady>d__19`, typedef 746, token `0x020002ec`,
dono `PazuCore.DeepLink.DeepLinkManager`. Base: fila revisão 2124, main HEAD `91983211`, filho em
estado `pending`, disposição `conditional_dependency_pending`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (172 bytes, SHA `7e018d52539100df485a69c5b5c5b425253676c53446ca76833cbd401e49d7fd`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**. Resultado salvo em `move-next.asm.txt` (43 instruções lineares). Cruzamento com o censo: **43/43 endereços alcançáveis, 6/6 calls, arestas taken idênticas (6/6, strict; o único RET em `0x1cd6e90` é contado separadamente, nunca como taken)** ao `census.json` (SHA `ada1c47ba0f2503289a4a0d410cb0d55dc017728d60903f58e71ed8fe5b704e1`). Janela `0x1cd6dec..0x1cd6e98`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. **Diferente dos irmãos deste sub-lote, esta máquina NÃO tem jump table: o conjunto alcançável do censo é a janela inteira; não há corpos inalcançáveis.**

2. **Tabela de transições T0–T7** construída sobre esse desassembly:

   - Despacho: guarda lazy-init de 1 classe (`0x1cd6e04-0x1cd6e0c`, slot `0x41ae000+0x550`, flag `[x20,#0xf27]`); `ldr state` em `0x1cd6e18`, `cmp #2` → `b.hs 0x1cd6e20` para fora-de-faixa (`return false`). Estados 0 e 1 executam o **mesmo** corpo — não há ramificação por estado entre eles.

   - Corpo de espera (`0x1cd6e24`): `state=-1`; guarda `0x1b8885c`; `BL PazuCore.KeychainManager.IsReady` em `0x1cd6e48` (nomeado verbatim pelos `metadata_targets` do censo: token `0x06000f99`, `method_definition_index` 3992, vaddr `0x1c9a210`); `tbz w0,#0` em `0x1cd6e4c` → yield quando não pronto; quando pronto, invoca o delegate `aciton` (+0x20, grafia original do .cs) via `blr x9` em `0x1cd6e64` e retorna `false`.

   - Yield (`0x1cd6e70`): `Current=null` com write barrier, próximo estado 1, `return true`. Na próxima chamada (estado 1) o mesmo corpo de espera roda de novo — o loop é `while (!IsReady()) yield return null`.

   - Sumidouro: 1 `cbz` (`aciton` nulo, `0x1cd6e54`) → `BL 0x1b88980` em `0x1cd6e94` (última instrução da janela); efeitos desconhecidos (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`: **não medidos** nesta rodada (só stubs no .cs; getters com hint `//Length: 8` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (re-verificado): classe `d__19` na linha 17 (3 campos: `<>4__this` ausente — só `<>1__state` +0x10, `<>2__current` +0x18 e `aciton` +0x20, grafia original; linhas 19-21), factory `WaitForKeychainReady` nas linhas 138-139 com `[IteratorStateMachine]`.

4. **Fila (rev 2124, cópia local verificada `batch-04/tasks_base.json`)** — registro do filho: estado `pending`, dependências `T022/T023/T024/T025`. Lido apenas; não modificado. SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`, 4.436.886 bytes.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine (token `0x0600075c`, vaddr `0x3ccbf8c`, guards, icall `StartCoroutineManaged2`, overloads StopCoroutine/StopAllCoroutines) como conhecidos-porém-externos; o wrapper de início **deste** filho não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 43 instr. (censo), 172 B, arestas, 6 calls (censo) | `census.json` + `census.bin` | `ada1c47b…` / `7e018d52…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `97415c31…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | ver `claim.json` |
| Identidade IsReady (verbatim) | `census.json` `metadata_targets` | `ada1c47b…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025 | `batch-04/tasks_base.json` (rev 2124) | `40c16953…` |
| Aceite do filho / escopo do lote 4 | `batch-04/specs_sub-batch-16.json` | ver `_evidence.json` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma: censo == desassembly em endereços, calls e arestas (43/43, 6/6, 6/6); offsets Cpp2IL == uso no MoveNext. Não há jump table nem corpos inalcançáveis nesta janela.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper `0x1b88980` (sumidouro de falha de nulo) — semântica exata no caminho de nulo desta máquina (1 site).

- **U2** — O helper de guarda `0x1b8885c` e a identidade da classe inicializada por `0x1b886e8` (slot `0x41ae000+0x550`).

- **U3** — Semântica do scheduler Unity do `yield return null` e do StartCoroutine — sem duração de frame medida; ordem de retomada, pausa/timescale, destruição do host e StopCoroutine não observados.

- **U4** — Corpos dos callees: o que `KeychainManager.IsReady` verifica (e se tem efeitos colaterais) e o que o delegate `aciton` faz (alvo conhecido só em runtime).

- **U5** — Regiões de exceção completas e corpos completos de todos os métodos desta máquina (só MoveNext foi medido, e só dentro da janela de inspeção).

- **U6** — Internos dos helpers: `0x1b886e8` (lazy class init), `0x1b8885c` (guarda pré-chamada) e `0x1b88694` (write barrier).

- **U7** — Efeito do Dispose, StopCoroutine, destruição do host, pausa/timescale e cancelamento — externos a esta máquina. Diferente do piloto, Dispose NÃO pode ser afirmado como noop aqui.

- **U8** — Estrutura interna da factory, `.ctor`, Dispose, `get_Current` e Reset além dos stubs do .cs; em particular se a factory passa estado 0, o que Dispose limpa (se algo), o que `get_Current` retorna, se Reset lança, e como a coroutine é iniciada.

- **U9** — Unknowns de dependência T022, T023, T024, T025 — a certificação final desta máquina depende deles, e este trabalho delimitado NÃO espera a conclusão deles. T024 não reconciliado (bloqueador do aceite do pai); T025 parcial (mesmo motivo); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida é escondida ou fabricada.

- **U10** — Identidades estáticas: qual classe o slot lazy-init nomeia; o que a flag `[x0,#0xe0]` é; o que os slots `[x8,#0x18]`/`[x8,#0x28]`/`[x8,#0x40]` do delegate são no layout do `Action`.

- **U11** — Cobertura global async/evento/coroutine — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento, retomada, parada e destruição do host vivem fora deste recorte.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9).
- O registro da fila foi re-verificado contra a rev 2124 (`batch-04/tasks_base.json`, SHA `40c16953…`, cópia local verificada da main HEAD `91983211`).
