# Notas — T026/STATE_MACHINE/02001601 (filho 12/20 do sub-lote 8)

Máquina: `<Flicker>d__42`, typedef 5631, token `0x02001601`,
dono `PWC.Level.LevelLight`. Base: main HEAD `9491571f`, tasks.json revisão
1919, filho em estado `pending`, disposição `required_historical_169`,
dependências `T022, T023, T024, T025`. Trabalho local apenas: nenhuma
escrita no GitHub, nenhuma alteração na fila, nenhum clone, nenhum script
do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (35.991 bytes, SHA
     `1795b81b494563e72e702bd5954a086112e2113446944c386dbc0ab548651b51`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (632 bytes, SHA
     `a436b06193f161b56355e0806b183c7b0adafcd6d6f55836eb24077512ba45fb`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.857 bytes, SHA
     `2529da33f81dc1b5ee5194271dac78fa5fdd46229d3713f0a97ca28db5677735`).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `fee96d0c8ae73295ec90b53aa7f52ec88756d63d167c2569ecb5b104fe56bd20`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `4741a9cff7dbb695dc41cb5f3c14dfb206d2457f3ac02f718b76fa84f0445552`): **158/158 endereços alcançáveis, 16/16 calls,
   31/31 taken edges idênticos**. Janela `0x22b78e0..0x22b7b58`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T12** construída sobre esse desassembly:
   - Três estados (0, 1, 2): despacho `cmp #2` → estado 2, `cmp #1` →
     estado 1, resto (exceto 0) → `false`. Sem dispatch virtual (`BLR`) e
     sem `StartCoroutine`.
   - Estado 0: `state=-1`; vai direto para o caminho de espera longa
     (`Random.Range(1.0, 3.0)` → `WaitForSeconds` → yield, `state=1`).
   - Estado 1: `state=-1`; `set_sprite(_offSprite)`; `_lightOnObjects`
     `SetActive(false)` um a um; `_lightOffObjects` `SetActive(true)`;
     espera curta `Random.Range(float@0xb2fdfc, 0.5)` → `WaitForSeconds`
     → yield, `state=2`.
   - Estado 2: `state=-1`; `set_sprite(_onSprite)`; `_lightOnObjects`
     `SetActive(true)`; `_lightOffObjects` `SetActive(false)`; cai no
     caminho de espera longa → yield, `state=1`.
   - Os estados 1 e 2 alternam para sempre: **não há caminho de conclusão**
     a partir deles — a máquina só para por StopCoroutine/destruição do
     host (fora deste recorte, U7).
   - Cauda de yield compartilhada (`0x22b7b24`): write barrier, `state =
     w21` (1 ou 2), `return true`.
   - Nulls → helper `0x1b88980` (`0x22b7b54`, última instrução); índice
     fora do array → helper `0x1b88988` (`0x22b7b50`, `b.hs` nos 4 loops —
     na prática morto, pois o índice já é verificado contra o `Length`
     recarregado a cada iteração).
4. **Cpp2IL** — `LevelLight.cs` (4.857 bytes, SHA `2529da33…`): classe
   `d__42` nas linhas 6–42 (3 campos: `<>1__state` `+0x10`, `<>2__current`
   `+0x18`, `<>4__this` `+0x20`); `get_Current` com `Length: 8` (linhas 15
   e 21, só hint); factory `Flicker()` com `[IteratorStateMachine]`
   (linhas 124–125). Campos do dono usados, todos nomeados:
   `_lightOnObjects` `+0x28`, `_lightOffObjects` `+0x30`, `_onSprite`
   `+0x38`, `_offSprite` `+0x40`, `_spriteRenderer` `+0x70`.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 158 instr., 632 B, arestas, 16 calls | `census.json` + `.bin` | `1795b81b…` / `a436b061…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `fee96d0c8ae73295ec90b53aa7f52ec88756d63d167c2569ecb5b104fe56bd20` (capstone 5.0.7) |
| Cross-check 158/158, 16/16, 31/31 | `crosscheck.json` | `4741a9cff7dbb695dc41cb5f3c14dfb206d2457f3ac02f718b76fa84f0445552` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `2529da33…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U12)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para este filho: campos do dono nomeados no `.cs`;
  layout de array IL2CPP (`+0x18` Length, `+0x20` dados) medido por
  forma de acesso.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido). Relevante aqui: a máquina nunca completa sozinha.
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor do literal float em `0xb2fdfc` (mínimo do `Random.Range`
  da espera curta; mesmo endereço usado como float do `EnterRamp` nos
  irmãos, valor não relido aqui).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b88988` (índice >= Length; 0x8 após o helper de
  null; `b.hs` morto na prática).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera aleatória, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: a máquina alterna os estados 1 e 2 sem fim e não
  tem caminho de conclusão próprio — se o aceite exigir término, isso
  precisa ser explicitado (parada externa via `StopTrackItems`-like ou
  destruição do host).
