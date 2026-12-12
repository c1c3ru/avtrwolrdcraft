# T026/STATE_MACHINE/020002c9 — notas do trabalhador

## O que foi medido

- `PazuCore.ForParents.ForParentsManager::<Start>d__22` (typedef 711, token `0x020002c9`, método mdi 5042, token `0x060013b3`, vaddr `0x1ccffe4`, 0 params).
- MoveNext desmontado do zero com capstone 5.0.7: **265/265 endereços**, **48/48 calls**, **taken STRICT 43/43**; o RET em `0x1cd0388` é contado separadamente, nunca como taken (o censo conta 44 não-fallthrough incluindo o RET).
- Janela `0x1ccffe4..0x1cd0408` (1.060 bytes); sem sumidouro de bounds; um único sumidouro null (`0x1b88980`, 20 cbz).
- Três estados (0, 1, 2) com dois yields diferentes: null (estado 1, caminho do editor) e `UnityWebRequestAsyncOperation` (estado 2, espera do HEAD request).
- 27 dos 48 calls carregam `metadata_targets` no censo; as identidades desses callees são citadas como metadado do censo, não como medições independentes.
- Factory, .ctor, Dispose, get_Current e Reset **não** medidos (só stubs no owner.cs).

## Proveniência

| arquivo | bytes | SHA-256 |
|---|---|---|
| `census.json` | 66.379 | `3b897afaba796936fb345ceea5acb27799de10a3d43e120ca69c270e147ac77e` |
| `census.bin` | 1.060 | `f2dead7f7029c6a0cedd73e7ca8ab449c74324b764217a4c0dc698e7d703b983` |
| `owner.cs` | 5.643 | `ff1bccfd06671ddaec9f6b0b8a1e822a2afc7797a05d784f4a22486ac5c11bc0` |
| `move-next.asm.txt` | (gerado aqui) | `fa408af099a230131f3d6de56036f92b7ed328dcb30d22af739f3a1fb6128829` |

- Base: main HEAD `91983211`, tasks.json rev 2124, SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`.
- `methods.move.file_offset` (`0x1ccbfe4`) é **derivado** (vaddr − 0x4000, mesmo deslocamento do filho-modelo), NÃO metadado do censo.
- `libil2cpp.so`, `global-metadata.dat` e `metadata_methods.jsonl` estão ausentes (404 na main) e não foram usados.
- Não foi usado código do repo; nenhum clone; nenhuma escrita no GitHub.

## Divergências

- Censo vs desassembly independente: nenhuma divergência (265/265 endereços, 48/48 calls, 43/43 taken STRICT).
- **Anomalia de receptor (U4):** `GetBaseUrl()` é método de instância (owner.cs linha 167), mas nenhuma instrução antes do BL em `0x1cd0258` carrega um receptor em `x0` em nenhum caminho que alcança a chamada. Como o receptor é suprido é uma questão aberta registrada honestamente; a identidade do callee vem do metadado do censo.
- **Anomalia de overload (U4):** o censo registra `String.Equals` com `parameter_count` 2, mas as duas chamadas passam um terceiro argumento `w2=5` (OrdinalIgnoreCase=5) e `x3=0`, sugerindo o overload de 3 argumentos com StringComparison; o overload exato não foi resolvido.
- O bloco do integrity-token (`0x1cd038c..0x1cd0400`) fica DEPOIS do RET em `0x1cd0388` e é alcançado apenas via `b.ge` em `0x1cd0368` (SDK Android ≥ 21); é código alcançável, não código morto.
- Apenas UM sumidouro de falha (null, 20 cbz); sem sumidouro de bounds.
- Os 12 lazy-inits do prólogo (`0x1b886e8`, byte `[x20,#0xedc]`) e o lazy-init no meio do corpo (`0x1cd03a0`, GOT `0x41ae000+0xe80`, byte `[x19,#0xcd2]`) são helpers não identificados.

## Unknowns (resumo)

- U1 — helper `0x1b88980` (sumidouro null): semântica exata desconhecida.
- U2 — valores estáticos/GOT (nome da cena, comparandos do Equals, nome do header, argumento do ShowErrorMessage, ponteiros de método dos delegates), identidades das classes dos lazy-inits, semântica do guard `0x1b8885c`.
- U3 — semântica do scheduler para os yields null e async op; sem duração medida.
- U4 — corpos dos callees e as duas anomalias (receptor de GetBaseUrl; overload do String.Equals); alvos dos dois delegates `Action` (ponteiros GOT `0x41b0000+0xf88` e `+0xe90`).
- U5 — regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- U6 — internos dos helpers `0x1b886e8`, `0x1b88970`, `0x1b88694`, `0x1b8885c`.
- U7 — Dispose, StopCoroutine, destruição do host, cancelamento — externos a esta máquina; Dispose NÃO pode ser afirmado como RET único aqui.
- U8 — factory, .ctor, Dispose, get_Current, Reset além dos stubs; call site do StartCoroutine não medido.
- U9 — **dependência condicional:** T024 não reconciliado, T025 parcial, T022/T023 não examinados; a certificação final desta máquina depende deles; o trabalho delimitado NÃO espera a conclusão deles.
- U10 — identidades estáticas e strings (nome da cena, comparandos, nome do header, argumento do ShowErrorMessage, valores dos campos estáticos).
- U11 — cobertura global: este contrato cobre exatamente uma máquina; sem afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1.147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato NÃO foi revisado independentemente; a revisão é obrigatória antes de `done`.
- A função de início sozinha NÃO certifica coroutine: scheduling, retomada, a espera do async op, stop e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset não foram medidos; Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9); a fila foi re-verificada na rev 2124 (main HEAD `91983211`).
- `semantic_completion: false`.
