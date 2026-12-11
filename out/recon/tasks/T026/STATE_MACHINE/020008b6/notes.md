# Notas — T026/STATE_MACHINE/020008b6 (filho 8/20 do sub-lote 3)

Máquina: `<CallCharacterCoroutine>d__5`, typedef 2228, token `0x020008b6`,
dono `Game.Level.LevelCharacterSummoningBellItemHandler`. Base: fila revisão
1919, main HEAD `9491571f`, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (272 bytes,
   SHA `fa006dc8c0f1b24b7918a73a92248c107bea3621ae107538fc1151835a116cb9`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `f0c9a19e6d65bc4c3bceff0aca32f3c59066d36753557913ddacad317b89ae3a`).
   Cruzamento com o censo: **68/68 endereços alcançáveis, 8/8 calls,
   9/9 taken edges idênticos** ao `census.json` (SHA
   `b331d1c1903b61deb0a9bfcde54d9d99761461cc10b9a50bc2a685ceb8eb504e`).
   Janela `0x1e567a4..0x1e568b4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho `cmp #1 / b.eq + cbnz` (padrão dos gêmeos 020007e4/
     020007e5): estado 0 → trabalho + yield; estado 1 → escrita
     de conclusão; outros → `return false` direto.
   - Estado 0: `state=-1`; instância estática do SoundManager lida
     dos static fields do tipo em GOT `0xb88`; `SoundManager.Play`
     (`_soundName (+0x28)`, 1.0f, 1.0f, 0, 0, 0, 0, null);
     `CallCharacter(_characterCaller (+0x20))`; yield
     `WaitForSeconds(3.0f)` com `state = 1`, `return true`.
   - Estado 1: `state=-1`; `_isInteractable (+0x30) = 1`;
     `return false` (o valor `false` é preparado em `w0` antes da
     escrita).
   - Prólogo: guarda de init lazy com **um** byte de flag para
     **duas** chamadas de init (GOT `0xb88` e `0xf80`).
   - Não há site de checagem de flag de tipo (`0x1b8885c`) nesta
     janela.
   - Guardas de nulo: todos os `cbz` convergem para o helper
     `0x1b88980` (`0x1e568b0`).
3. **Cpp2IL** — `LevelCharacterSummoningBellItemHandler.cs` (1.692 bytes,
   SHA `894371ea41776135e2830c77537b4af7c0658161f9ba430291c402f145554975`,
   re-verificado): classe `d__5` nas linhas 6–41 (**só 3 campos, sem
   display class**); factory `CallCharacterCoroutine` linhas 53–54;
   os três campos do dono (`_characterCaller`/`_soundName`/
   `_isInteractable`, linhas 44–47) são todos tocados em MoveNext.
   Todos os offsets conferem com os acessos medidos; números de
   linha medidos diretamente.
4. **Fila (rev 1919)** — registro do filho lido em
   `batch-01/sub-batch-3/tasks_rev1919.json`: estado `pending`,
   dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.
5. **Scheduler** — `inputs/t026_scheduler.json`: mesmas identidades do
   wrapper StartCoroutine do piloto como conhecidos-porém-externos.
   Nenhum call site de StartCoroutine foi medido para esta máquina (U8).

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 68 instr., 272 B, arestas, 8 calls | `020008b6/census.json` + `.bin` | `b331d1c1…` / `fa006dc8…` |
| Desassembly MoveNext (esta rodada) | `020008b6/move-next.asm.txt` | `f0c9a19e…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelCharacterSummoningBellItemHandler.cs` | `894371ea…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado pending, deps T022–T025, 0 attempts | `batch-01/sub-batch-3/tasks_rev1919.json` | `860d3e96…` |
| Aceite do filho / escopo do sub-lote | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Helpers fora da faixa gerenciada | `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json` | `ac14ebef…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` (filho 2 do piloto) | `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Diferença estrutural em relação ao piloto

Como nos filhos 1–7, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo).
- **U2** — helper `0x1b8885c` **não usado** por esta máquina (sem site).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds(3.0f)` =
  3,0 s de tempo escalado é comportamento do engine, não observado.
- **U4** — corpos de `SoundManager.Play`/`CallCharacter`; o censo diz
  `parameter_count` 7 para `Play` mas o desassembly seta **nove**
  slots de argumento — o papel dos extras é desconhecido; qual tipo
  está no GOT `0xb88`; mutabilidade dos campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem questão de layout `Vector3` nesta janela.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (68/68, 8/8, 9/9) e offsets Cpp2IL == acessos
observados. Observação de contagem (não é divergência de contrato):
o censo registra `parameter_count` 7 para `SoundManager.Play`, mas o
desassembly seta nove slots de argumento (`x0,x1,s0,s1,w2,w3,w4,w5,x6`)
— mesmo padrão do bloco de som do 02000802, onde o `Play` também foi
registrado com 9 valores. O papel dos slots extras não foi modelado
(U4).

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
