# Notas — T026/STATE_MACHINE/0200092a (filho 13/20 do sub-lote 3)

Máquina: `<Fill>d__14`, typedef 2344, token `0x0200092a`,
dono `Game.Level.LevelAquariumContainer`. Base: fila revisão 1919, main HEAD
`9491571f`, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita
no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

## O que foi medido (nesta rodada)

1. **Desassembly independente de MoveNext** — o `.bin` do censo (204 bytes,
   SHA `25f05b55f4a3c3e9e4c49b9b405543b0ad6aee2472ce51dd290467ac1364363b`,
   re-verificado) foi desmontado nesta rodada com **capstone 5.0.7**
   (ferramenta de sistema instalada via pip — não é código do repo).
   Resultado salvo em `move-next.asm.txt` (SHA
   `dae9c50fcb718eed13f4386d906c7a0a9583b18f5c5c9a04e576073e9f8981ae`).
   Cruzamento com o censo: **51/51 endereços alcançáveis, 7/7 calls,
   6/6 taken edges idênticos** ao `census.json` (SHA
   `86b50bd5ef877175425d9a4453bbd1db97d0355130d224e760d2477ebb845ce7`).
   Janela `0x1e7ad2c..0x1e7adf8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
2. **Tabela de transições T0–T8** construída sobre esse desassembly:
   - Despacho `cmp #2 / b.hs` — estados 0 e 1 compartilham um corpo.
   - Guarda de contagem: `_fishFoodInstances.Count ([+0x70],#0x18) >=
     _maxFilling (+0x60)` → `return false`.
   - Por tick: `AddFishFood(color)` com o `Color` capturado em `+0x28`
     passado como quatro floats em `s0/s1/s2/s3` (r/g/b/a); yield
     `WaitForSeconds` com duração **constante** — um float estático
     em `[0xb30000,#0x54]`, cujo **valor não foi lido** nesta rodada
     (U4); `state = 1`.
   - Guardas de nulo: `<>4__this` e `_fishFoodInstances` convergem
     para o helper `0x1b88980` (`0x1e7adf4`), última instrução da janela.
3. **Cpp2IL** — `LevelAquariumContainer.cs` (4.670 bytes, SHA
   `0e9ad514743ccfeaa58c739069f564ae1c5f3ec631c9db345cbd31cfdeaf4b58`,
   re-verificado): classe `d__14` nas linhas 58–94 (4 campos:
   `<>1__state`, `<>2__current`, `<>4__this`, `Color color +0x28`;
   sem display class); factory `Fill(Color color)` linhas 158–159;
   campos tocados: `_maxFilling (+0x60)` linha 137,
   `_fishFoodInstances (+0x70)` linha 140. Todos os offsets conferem;
   números de linha medidos diretamente. O mesmo arquivo contém a
   máquina irmã `<MakeFishEatFood>d__16` (filho 14) e as display
   classes `<>c__DisplayClass16_0/16_1/17_0` — não usadas aqui.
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
| MoveNext: 51 instr., 204 B, arestas, 7 calls | `0200092a/census.json` + `.bin` | `86b50bd5…` / `25f05b55…` |
| Desassembly MoveNext (esta rodada) | `0200092a/move-next.asm.txt` | `dae9c50f…` (capstone 5.0.7) |
| Classe/campos/métodos/factory Cpp2IL | `owner_cs/LevelAquariumContainer.cs` | `0e9ad514…` |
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

Como nos filhos 1–12, não existe contrato prévio por filho para esta
máquina. Este contrato é um **recorte MoveNext**: factory, ctor, Dispose,
get_Current (x2), Reset e start aparecem só com assinatura/linhas Cpp2IL,
sem janela nativa medida (U8) — e nenhum comportamento deles é afirmado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (guardas de nulo); seu call site é a última
  instrução da janela.
- **U2** — helper `0x1b8885c` **não** é chamado por esta máquina
  (registrado como ausência).
- **U3** — semântica do scheduler Unity; yield `WaitForSeconds` é
  comportamento do engine, não observado.
- **U4** — corpo de `AddFishFood` (se ele cresce `_fishFoodInstances`,
  o que faria a guarda de contagem progredir); **valor** do float
  estático de duração em `[0xb30000,#0x54]`; identidade do tipo do
  primeiro init do prólogo (GOT `0x41b8000+0x0`); mutabilidade dos
  campos entre retomadas.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose
  desta máquina não medido.
- **U8** — factory/ctor/Dispose/Current/Reset/start além das assinaturas.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — layout de `Color` (4 floats, HFA) nos registradores.
- **U11** — cobertura global: 1 das 449 máquinas.

## Divergências encontradas

Nenhuma — não há contrato prévio para divergir. Censo == desassembly em
todas as contagens (51/51, 7/7, 6/6) e offsets Cpp2IL == acessos
observados. Observações estruturais (não são divergências): estados 0 e 1
compartilham o corpo; término por contagem (não por tempo); duração do
`WaitForSeconds` é uma constante estática de valor não lido; o parâmetro
`Color` é capturado na máquina (`+0x28`) e passado como 4 floats.

## Ressalvas para a revisão

- Este contrato **não passou por revisão independente** — o done deste
  filho depende dela (fila: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine; a certificação
  final depende de T024/T025 (U9).
- Recorte MoveNext apenas: factory/ctor/Dispose/Current/Reset/start não
  foram medidos.
- `file_offset` de MoveNext (`0x1e3ad2c`) segue o delta de segmento
  `0x40000` medido nos vizinhos `0x1e4xxxx–0x1e7xxxx` (02000880, 020008bd,
  020008ca, 020008ef, 02000918); o censo não registra `file_offset` para
  MoveNext.
