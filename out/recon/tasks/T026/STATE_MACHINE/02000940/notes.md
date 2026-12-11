# Notas — T026/STATE_MACHINE/02000940 (filho 15/20 do sub-lote 3)

Máquina: `<SwitchSprite>d__7`, typedef 2366, token `0x02000940`,
dono `Game.Level.LevelButlerCaller`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (240 bytes,
   SHA `ff8e02f7eb61d6ac55333230c8bdb4a7f91820b55f44b4e6ef16573e6826879e`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `703b8ff371ad513a7fd4d9efe7baedce07a244f8cf6fe9e6715cb5f4e24a652d`).
   Cruzamento com o censo: **60/60 endereços alcançáveis, 8/8 calls,
   10/10 taken edges idênticos** ao `census.json` (SHA
   `b7787e412e4b2b510791446b749bb249b5f500b679a7b5b645045747422b505d`).
   Janela `0x1e81290..0x1e81380`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho `cmp #1 / b.eq / cbnz` — dois estados com caminhos
     distintos.
   - Estado 0: `CallCharacter(_characterCaller)` +
     `set_sprite(_spriteRenderer, _onSprite)` + yield
     `WaitForSeconds(3.0f)`, `state = 1`.
   - Estado 1: `set_sprite(_spriteRenderer, _offSprite)` +
     `_isInteractable (+0x48) = 1` (depois de `w0 = 0` já preparado)
     + `return false`. A coroutine roda exatamente dois ticks
     (0 → 1 → fim) e completa sozinha — sem ciclo.
   - Guardas de nulo: `<>4__this`, `_characterCaller` e
     `_spriteRenderer` convergem para o helper `0x1b88980`
     (`0x1e8137c`), última instrução da janela.
3. **Cpp2IL** — `LevelButlerCaller.cs` (1.768 bytes, SHA
   `a21091b52fbfecc3904ce532dd136131f8d3f95b5fad424784448c0cfabe097d`,
   re-verificado): classe `d__7` nas linhas 6–40 (**só 3 campos, sem
   display class**); factory `SwitchSprite` linhas 59–60; campos
   tocados: `_spriteRenderer (+0x20)` linha 44, `_onSprite (+0x28)`
   linha 46, `_offSprite (+0x30)` linha 48, `_characterCaller (+0x38)`
   linha 50, `_isInteractable (+0x48)` linha 53. Todos os offsets
   conferem; números de linha medidos diretamente.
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
| MoveNext: 60 instr., 240 B, arestas, 8 calls | `02000940/census.json` + `.bin` | `b7787e41…` / `ff8e02f7…` |
| Desassembly MoveNext (esta rodada) | `02000940/move-next.asm.txt` | `703b8ff3…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelButlerCaller.cs` | `a21091b5…` |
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

Como nos filhos 1–14, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds(3.0f)` é
  comportamento do engine, não observado.
- **U4** — corpos de `CallCharacter`/`set_sprite`; registrador extra
  `x2` antes de `set_sprite`; papel de `_soundName` (nunca lido);
  mutabilidade dos campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só o literal 3.0f); questão `LeanTween.move` só para o revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (60/60, 8/8, 10/10) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): dois estados
com caminhos distintos; a coroutine completa sozinha em dois ticks
(única até aqui com término próprio por estado, sem guarda de contagem
ou flag); `_isInteractable = 1` é o sinal de conclusão.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e41290`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b); o censo não registra
  `file_offset` para MoveNext.
