# Notas — T026/STATE_MACHINE/020009bd (filho 19/20 do sub-lote 3)

Máquina: `<WaitAndClose>d__5`, typedef 2491, token `0x020009bd`,
dono `Game.Level.LevelTicketGateReader`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (200 bytes,
   SHA `97ac026ef5e0eba8c901247ac35734375858b5f696696387a7a1ad4a63f4fceb`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `7b60f51c7577b064713829501bfb473ab87751393fd6190427ad56358e96d51f`).
   Cruzamento com o censo: **50/50 endereços alcançáveis, 7/7 calls,
   7/7 taken edges idênticos** ao `census.json` (SHA
   `3a36281e5da525b53bb452d8e4009b78280231ae1513d43f4ef7148fd23bf749`).
   Janela `0x1eca3f4..0x1eca4bc`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Dois estados com caminhos distintos: estado 0 só espera 2.5s (não
     toca `<>4__this` — sem guarda de nulo nesse caminho); estado 1
     chama `ToggleState(_door)` + `set_sprite(_spriteRenderer,
     _offSprite)` e retorna false. A coroutine roda exatamente dois
     ticks (0 → 1 → fim) e completa sozinha — sem ciclo.
   - Espelho do irmão 02000940 (`SwitchSprite`), com a espera primeiro
     e o trabalho depois.
   - Guardas de nulo (só no estado 1): `<>4__this`, `_door` e
     `_spriteRenderer` convergem para o helper `0x1b88980`
     (`0x1eca4b8`), última instrução da janela.
3. **Cpp2IL** — `LevelTicketGateReader.cs` (1.584 bytes, SHA
   `479cdba92d0e509fa23c1cfe203ae79e41c6cbbbebce1a1351999f341abb1b8d`,
   re-verificado): classe `d__5` nas linhas 7–41 (**só 3 campos, sem
   display class**); factory `WaitAndClose` linhas 57–58; campos
   tocados: `_spriteRenderer (+0x58)` linha 45, `_offSprite (+0x68)`
   linha 49, `_door (+0x70)` linha 51. `_onSprite (+0x60)` nunca é lido
   em MoveNext. Todos os offsets conferem; números de linha medidos
   diretamente.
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
| MoveNext: 50 instr., 200 B, arestas, 7 calls | `020009bd/census.json` + `.bin` | `3a36281e…` / `97ac026e…` |
| Desassembly MoveNext (esta rodada) | `020009bd/move-next.asm.txt` | `7b60f51c…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelTicketGateReader.cs` | `479cdba9…` |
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

Como nos filhos 1–18, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds(2.5f)` é
  comportamento do engine, não observado.
- **U4** — corpos de `ToggleState`/`set_sprite`; registradores extras
  `x1` (ToggleState) e `x2` (set_sprite); papel de `_onSprite` (nunca
  lido); mutabilidade dos campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — sem tráfego de `Vector2`/`Vector3`/`Color` nesta máquina
  (só o literal 2.5f); questão `LeanTween.move` só para o revisor.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (50/50, 7/7, 7/7) e offsets Cpp2IL == acessos
observados. Observação estrutural (não é divergência): o estado 0 não
toca `<>4__this` — a coroutine espera 2.5s antes de qualquer acesso ao
dono.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e8a3f4`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e8xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918, 0200092a, 0200092b, 0200095e, 0200098b,
  020009bb); o censo não registra `file_offset` para MoveNext.
