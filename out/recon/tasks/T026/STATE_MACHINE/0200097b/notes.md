# Notas — T026/STATE_MACHINE/0200097b (sub-lote 10 do lote 2, T026)

Máquina: `<<LoadCloudSprites>g__DefaultIndices|0>d`, typedef 2424, token `0x0200097b`,
dono `Game.Level.LevelHelicopterCloudsSpawner`. Base: fila revisão 2087, main HEAD `08a0ac61`, filho em
estado `pending`, disposição `required_additional_game_candidate`, dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (108 bytes, SHA `7bfdefb696b6b6da869fb81ae7b4448e98de6eecfa154605e4920008b5aeae82`, re-verificado) foi desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema instalada via pip — não é código do repo). Resultado em `move-next.asm.txt` (SHA `c4c52811ce26980389b2f70bb7c183ca50ab8061b180bdd46a47bda56fa393bf`, 1135 bytes — o `_evidence.json` registra 1131 bytes, ver Divergências). Cruzamento com o censo: **27/27 endereços alcançáveis, 1/1 call, 6/6 taken edges idênticos** ao `census.json` (SHA `1e4d8e918bccb41a840d0a4c3ce96f2ce74f4a705db773616600a54d75de3bb2`). Janela `0x1eb8474..0x1eb84e0`, status `bounded_flow_only`, `complete_body_proven=false`, `exception_edges_recovered=false`. Nenhuma jump table, nenhum `br` indireto — o censo está completo para esta janela; não foi preciso reescrever `calls[]`/crosscheck.

2. **Tabela de transições T0–T5** construída sobre esse desassembly:

   - Despacho: `ldr state` em `0x1eb8478`, `cmp #1` → estado 1 (`0x1eb849c`), `cbnz -> 0x1eb84c0` (qualquer outro estado → `false`).

   - Estado 0 (`0x1eb8474`): `state=-1` em `0x1eb8494` **antes** do null check e da leitura do bound; `i=1` guardado em `<i>5__2` (+0x28) em `0x1eb84ac`; `cloudSetCount` lido de `<>4__this` (+0x10) em `0x1eb84b4`; `i<=count` → `state=1` e `Current=i` num único `stp` em `0x1eb84cc`, `return true`. Com count 0 ou negativo, a primeira entrada já termina com `false`.

   - Estado 1 (`0x1eb849c`): `state=-1` em `0x1eb84a4`; `i++` (`add w9,w9,#1`, 32 bits, em `0x1eb84a8`) guardado em `0x1eb84ac`; o bound é **relido a cada resume** (`0x1eb84b4`); `i<=count` → yield, senão `false` (término).

   - Esta máquina **não é uma coroutine Unity**: não há `WaitForSeconds`, alocação, chamada gerenciada ou objeto de yield — cada yield é o próprio `int i` (sequência 1..cloudSetCount), e `MoveNext` é síncrono. A única call da janela é o sumidouro de nulo `BL 0x1b88980` em `0x1eb84dc` (última instrução), alcançado só quando `<>4__this` é nulo (`cbz x8`, `0x1eb84b0`); efeito desconhecido (U1).

   - `Dispose`/`get_Current`/`Reset`/`.ctor`/`GetEnumerator`: **não medidos** nesta rodada (só stubs no .cs, linhas 16–49; getters com `[DebuggerHidden]` — hint, não corpo medido).

3. **Cpp2IL** — `owner.cs` (5688 bytes, SHA `d3703a6264bf73539b3fd402b2c48cdcd5d64498f336fe720be0773e6d9036d7`, re-verificado): classe `d` nas linhas 8–51 (5 campos), `<>c__DisplayClass31_0` nas linhas 6–60 com `cloudSetCount` (+0x10) na linha 53, factory `<LoadCloudSprites>g__DefaultIndices|0` nas linhas 57–58 com `[IteratorStateMachine]`, constantes `L160_CLOUD_COUNT = 19` e `L63_CLOUD_COUNT = 4` nas linhas 93 e 95, `GetCloudSetCount` stub na linha 151, `LoadCloudSprites` stub na linha 159.

4. **Fila (cópia local rev 2087)** — registro do filho lido em `batch-02/tasks-main.json` (SHA `dd1564be762723c26f1e76cbd869ffb12e306976e657b78f67f434e9ed836ab7`, igual à base do lote): estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.

5. **Scheduler** — `inputs/t026_scheduler.json`: identidades do wrapper StartCoroutine como conhecidos-porém-externos; **não aplicáveis** a esta máquina (iterador síncrono, sem interação com o scheduler na janela medida). O sítio de consumo (provável `foreach` em `LoadCloudSprites`) não foi medido.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 27 instr., 108 B, arestas, 1 call | `census.json` + `census.bin` | `1e4d8e91…` / `7bfdefb6…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c4c52811…` (capstone 5.0.7) |
| Classe/campos/factory Cpp2IL | `owner.cs` | `d3703a62…` |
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

- `_evidence.json` registra `move-next.asm.txt` com 1131 bytes, mas o arquivo tem 1135 bytes. O SHA `c4c52811…` confere exatamente, então o conteúdo é o desassembly registrado; só a contagem de bytes registrada está errada em 4. Nenhuma outra divergência: censo == desassembly em endereços, calls e arestas; offsets Cpp2IL == uso no MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json)

- **U1** — Helper 0x1b88980 — semântica exata no único caminho de nulo (`<>4__this` nulo): joga, retorna ou nunca retorna?
- **U2** — Regiões de exceção completas e corpos completos de todos os métodos da máquina (só MoveNext medido, só dentro da janela).
- **U3** — Consumo do iterador: quem chama a factory, quando, quantas vezes, término prematuro, destruição do host — nada observado.
- **U4** — Estrutura interna de factory, `.ctor`, Dispose, get_Current e Reset além dos stubs do .cs; em particular se a factory passa state 0, o que Dispose limpa, o que get_Current retorna (presumido +0x14, não medido) e se Reset joga.
- **U5** — Dependências T022, T023, T024, T025 — a certificação final depende delas; T024 não reconciliado e T025 parcial (blockers do aceite do pai); T022/T023 não examinados nesta rodada. Nenhuma dependência requerida escondida ou fabricada.
- **U6** — Quem define/muta `cloudSetCount` entre resumes (corpo de `LoadCloudSprites` não medido); e o edge de overflow `int.MaxValue` (incremento 32 bits + comparação com sinal): término não garantido nesse bound extremo — teórico, não observado.
- **U7** — Cobertura global — este contrato cobre exatamente uma máquina; nenhuma afirmação sobre os outros 448 filhos do T026, os 458 eventos ou os 1147 candidatos a closure.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine — e aqui nem há coroutine: é um iterador síncrono de ints, sem scheduler, sem `WaitForSeconds`, sem `StartCoroutine` na janela medida.
- Diferente do piloto, **factory, .ctor, Dispose, get_Current e Reset NÃO foram medidos nesta rodada** (só nomes/assinaturas do .cs): nenhuma afirmação sobre o corpo deles — em particular, Dispose NÃO pode ser afirmado como noop aqui.
- A certificação final depende de T024/T025 (U5).
- O gate desta rodada (`gate_0200097b.py`, em `batch-02/sub-batch-10/`) passou: 27/27 endereços, 1/1 call, 6/6 taken edges; todos os endereços citados em `evidence_sites`/`calls[]`/prosa são instruções reais da janela (alvos: só `0x1b88980` como alvo de BL e `0x1eb84e0` como limite exclusivo); todas as linhas .cs citadas resolvem para declarações reais.
