# T026/STATE_MACHINE/020002d2 — notas do trabalhador

## O que foi medido

- `PazuCore.EndSession.EndSessionCanvas::<Start>d__8` (typedef 720, token `0x020002d2`, método mdi 5073, token `0x060013d2`, vaddr `0x1cd17f8`, 0 params).
- MoveNext desmontado do zero com capstone 5.0.7: **171/171 endereços**, **29/29 calls**, **taken STRICT 19/19**; o RET em `0x1cd1a9c` é contado separadamente, nunca como taken (o censo conta 20 não-fallthrough incluindo o RET).
- Janela `0x1cd17f8..0x1cd1aa4` (684 bytes); sem sumidouro de bounds; um único sumidouro null (`0x1b88980`, 2 cbz).
- Três estados (0, 1, 2) com dois yields diferentes: null (estado 1, caminho do editor) e `WaitUntil` (estado 2, predicado `<>c.<Start>b__8_0`).
- 8 dos 29 calls carregam `metadata_targets` no censo; as identidades desses callees são citadas como metadado do censo, não como medições independentes.
- Factory, .ctor, Dispose, get_Current e Reset **não** medidos (só stubs no owner.cs).

## Proveniência

| arquivo | bytes | SHA-256 |
|---|---|---|
| `census.json` | 38.560 | `1e39f0de25de40bc3c2332f18e33c9a53c9910b5bd3392c2d51855aa34e0b36e` |
| `census.bin` | 684 | `faee9bee7337bfb478a127547dae3db8a024b9f81a66800315577991367306c6` |
| `owner.cs` | 2.275 | `e71189a630cc60fc8a351a81624f63a44d75fb23f03e460e46253f3a5568df18` |
| `move-next.asm.txt` | (gerado aqui) | `20d5a2bc0be557ef4c142400741b24a1a9f9c7968de1f5beda90142c1f5fcbef` |

- Base: main HEAD `91983211`, tasks.json rev 2124, SHA `40c1695398c0309b995918b6dd94b268bfa2279a3e6c28712c23a65b0670c1aa`.
- `methods.move.file_offset` (`0x1ccd7f8`) é **derivado** (vaddr − 0x4000, mesmo deslocamento do filho-modelo), NÃO metadado do censo.
- `libil2cpp.so`, `global-metadata.dat` e `metadata_methods.jsonl` estão ausentes (404 na main) e não foram usados.
- Não foi usado código do repo; nenhum clone; nenhuma escrita no GitHub.

## Divergências

- Censo vs desassembly independente: nenhuma divergência (171/171 endereços, 29/29 calls, 19/19 taken STRICT).
- **Unload fire-and-forget:** `SceneManager.UnloadSceneAsync` é chamado em `0x1cd198c` e o `AsyncOperation` retornado é DESCARTADO — nunca armazenado, nunca dado yield. A coroutine não espera o unload; ela espera o predicado do `WaitUntil`.
- **Bool da classe-base:** os caminhos terminais escrevem `1` no byte em owner `+0x28` (`strb` em `0x1cd1a88`); `+0x28` NÃO é declarado no owner.cs (os campos do dono começam em `+0x30`) — pertence à classe-base `SceneButtonsCanvasBase`, cujo .cs não está na evidência.
- **Único `blr` do sub-lote:** chamada virtual em `0x1cd1a64` (alvo `[vtable+0x188]`, `x1=[vtable+0x190]`); o método-alvo não foi identificado (U4).
- **Callee fora da janela:** `InitWithNextGameData` tem vaddr `0x1cd1aa4`, exatamente o fim exclusivo / próximo início de metadados desta janela — o corpo dele está fora da janela medida.
- Apenas UM sumidouro de falha (null, 2 cbz); sem sumidouro de bounds.
- Os 8 lazy-inits do prólogo (`0x1b886e8`, byte `[x20,#0xee8]`) são helpers não identificados.

## Unknowns (resumo)

- U1 — helper `0x1b88980` (sumidouro null): semântica exata desconhecida.
- U2 — valores estáticos/GOT (nome da cena, valor estático comparado no estado 0, ponteiro de classe do `<>c`, ponteiro de classe do `Func<>`, ponteiro de método do delegate `0x41b1000+0xd0`), identidades das classes dos lazy-inits, semântica do guard `0x1b8885c`.
- U3 — semântica do scheduler para os yields null e `WaitUntil`; sem duração medida.
- U4 — corpos dos callees; alvo da chamada virtual; ctor do delegate `0x2b2b114` e seu método-alvo (presumido `<>c.<Start>b__8_0`, NÃO provado); corpo do predicado `<Start>b__8_0` (owner.cs linha 15).
- U5 — regiões de exceção completas e corpos completos (só MoveNext medido, dentro da janela).
- U6 — internos dos helpers `0x1b886e8`, `0x1b88970`, `0x1b88694`, `0x1b8885c` e `0x2b2b114`.
- U7 — Dispose, StopCoroutine, destruição do host, cancelamento — externos a esta máquina; Dispose NÃO pode ser afirmado como RET único aqui.
- U8 — factory, .ctor, Dispose, get_Current, Reset além dos stubs; call site do StartCoroutine não medido.
- U9 — **dependência condicional:** T024 não reconciliado, T025 parcial, T022/T023 não examinados; a certificação final desta máquina depende deles; o trabalho delimitado NÃO espera a conclusão deles.
- U10 — identidades estáticas e strings (nome da cena, valor estático do estado 0, bool da classe-base em `+0x28`).
- U11 — cobertura global: este contrato cobre exatamente uma máquina; sem afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1.147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato NÃO foi revisado independentemente; a revisão é obrigatória antes de `done`.
- A função de início sozinha NÃO certifica coroutine: scheduling, retomada, a espera do `WaitUntil`, stop e destruição do host vivem fora deste recorte.
- Factory, .ctor, Dispose, get_Current e Reset não foram medidos; Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U9); a fila foi re-verificada na rev 2124 (main HEAD `91983211`).
- `semantic_completion: false`.
