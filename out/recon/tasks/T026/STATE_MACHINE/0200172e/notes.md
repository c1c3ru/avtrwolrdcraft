# Notas — T026/STATE_MACHINE/0200172e (filho 1/9 do sub-lote 9)

Máquina: `<Start>d__38`, typedef 5932, token `0x0200172e`,
dono `PWC.Level.LevelManager`. Base: fila revisão 1919, main HEAD `9491571f`, filho em
estado `pending`, disposição `required_historical_169`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada via raw.githubusercontent.com** (um download por vez,
   com pausa), SHAs verificados antes do uso:
   - `census.json` — SHA `36ef00714b3d455fa7c8aeaa0a749f3cc01538782f5ab8a012fd1f817b5e1dca`
     (confere com a spec; 20.744 bytes).
   - `movenext.bin` — SHA `0f7e52ec68b572cb06cca80d3f60a456c864bdc89f9172ae99a68bc52b658ae6`
     (confere com o `inspection.sha256` do census; 348 bytes).
   - `owner.cs` (`PWC/Level/LevelManager.cs`) — SHA
     `bae3f18957069995689388dc9f443a1cdf30d9c1d8b010f61a7d459f5b515683`
     (6.567 bytes).
   - `tasks-1919.json` (fila no main, baixada uma vez para o sub-lote) — SHA
     `860d3e96b154e3dee48243d5f2ba1fb7e7ee00fccaf18c870c97092b6a100502`
     (4.125.608 bytes, revisão 1919); este filho: `pending`, `attempts=[]`,
     `lease=null`, `review=null`.
2. **Desassembly independente de MoveNext** — o `.bin` (348 bytes) foi
   desmontado nesta rodada com **capstone 5.0.7** (ferramenta de sistema via
   pip — não é código do repo). Resultado salvo em `move-next.asm.txt` (SHA
   `c19a1965b4ed4a00504d1f7d460321b91343d448ba75de5ee80e2c1f43ea3497`).
   Cruzamento com o censo: **87/87 endereços alcançáveis, 14/14 calls,
   10/10 taken edges idênticos** ao `census.json`. Janela
   `0x2314d58..0x2314eb4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Prólogo + guarda lazy-init: flag em `0x44fe0e4`; se unset, quatro BLs
     `0x1b886e8` (GOT slots `0xbb8`, `0xc90`, `0xb88`, `0xc98`).
   - Despacho: `state` em `0x2314da8`, `cmp #1`, `b.eq 0x2314e5c` (estado 1),
     `cbnz -> 0x2314e9c` (qualquer outro estado → `false`).
   - Estado 0: `state=-1` em `0x2314dc4` **antes** de `get_IsEditor`
     (`0x1ca6610`, `0x2314dc8`); não-editor → caminho Init (T5); editor →
     comparação com null via `op_Equality` (`0x3ccb8d8`, `0x2314e08`).
   - Editor + valor comparado nulo → `LoadScene(scene, Single)`
     (`0x3cdc214`, `0x2314e40`, `w1=1`), `Current = null` (`0x2314e44`,
     write barrier `0x2314e50`), `state = 1` (`0x2314e54`), `return true`.
     Único yield do grafo.
   - Estado 1: `state=-1` em `0x2314e60`, `UnloadSceneAsync(scene)`
     (`0x3cdc65c`, `0x2314e8c`, retorno ignorado), cai no caminho Init.
   - Caminho Init compartilhado (T5): `<>4__this` nulo → helper `0x1b88980`
     (`0x2314eb0`); senão `LevelManager.Init()` (`0x2311714`, `0x2314e98`),
     `return false`. Todo término passa por aqui — `Init()` exatamente uma
     vez por execução que chega ao término.
   - Sem delegates no MoveNext (nenhum `BLR` na janela); 3 ocorrências do
     helper de guarda `0x1b8885c`, cada uma condicionada a `[x0,#0xe0]==0`.
4. **Cpp2IL** — `LevelManager.cs` (6.567 bytes, SHA `bae3f189…`,
   re-verificado): classe `d__38` nas linhas 35–70 (3 campos, linhas 37–39:
   `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20); `get_Current`
   com `Length: 8` nas linhas 44 e 50; `Start()` com
   `[IteratorStateMachine(typeof(<Start>d__38))]` nas linhas 242–243.
5. **Fila (rev 1919, baixada do main)** — registro do filho: estado
   `pending`, dependências `T022/T023/T024/T025`, 0 attempts, `lease=null`,
   `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json` (SHA `1fe20c4f…`): identidades
   do wrapper StartCoroutine/StopCoroutine citadas só como externos; a entrada
   desta máquina é o método-mensagem Unity `Start()`, não `StartCoroutine`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 87 instr., 348 B, arestas, 14 calls | `census.json` + `movenext.bin` | `36ef0071…` / `0f7e52ec…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `c19a1965…` (capstone 5.0.7) |
| 3 campos, offsets, `Start()` + `[IteratorStateMachine]` | `owner.cs` | `bae3f189…` |
| Estado pending, deps T022–T025, 0 attempts | `tasks-1919.json` (rev 1919, main) | `860d3e96…` |
| Aceite do filho / escopo do sub-lote 9 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Wrappers Start/Stop, guards, icalls (externos) | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Entrada do censo (87 instr., 348 B) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Formato do contrato (modelo) | `pilot-results/02000278/result.json` | `3eb4c173…` (medido nesta rodada; o notes do piloto cita o SHA pré-fix-up `f90b96c3…`) |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
(`T032/coroutines.jsonl`, `RECON_COROUTINES.md`, `AVATAR_WORLD_MASTER_PLAN.md`,
`loading_fade_contract.json`) também não estão presentes localmente e não
foram usados.

## O que NÃO foi reaproveitado do piloto

Diferente do filho piloto `02000278`, este filho **não tem contrato prévio
de produtor** (nenhum `t026_condition.json` equivalente). Nada foi carregado
verbatim de outro filho: métodos que não sejam MoveNext (factory/Start,
ctor, Dispose, get_Current ×2, Reset) constam só como declarações Cpp2IL,
com `vaddr`/`token`/`method_definition_index` nulos e corpos **não medidos**
(U8) — em particular, Dispose **não** é afirmado como um único `RET` e Reset
**não** é afirmado como throw de `NotSupportedException` nesta máquina.
Os endereços de helper `0x1b886e8`/`0x1b88694`/`0x1b88980` recorrem nesta
janela e são referenciados, não assumidos; o helper de guarda `0x1b8885c`
(3 sites) é novo e tem unknown próprio (U2).

## Divergências encontradas

Nenhuma: o censo bateu integralmente com o desassembly (87/87, 14/14,
10/10); os campos/offsets Cpp2IL batem com a identidade do censo; o
registro da fila rev 1919 bate com a spec. `divergences: []` no contrato.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U11)

- **U1** — helper `0x1b88980` (this nulo). Mesmo endereço do U1 do piloto.
- **U2** — helper de guarda `0x1b8885c` (3 sites, condicionado a
  `[x0,#0xe0]==0`); semântica exata desconhecida.
- **U3** — semântica do scheduler Unity (Start-como-coroutine, yield nulo
  de um frame, parada, destruição do host).
- **U4** — identidades dos objetos carregados via GOT (cena em `0xc98`,
  valor comparado `x21`, objetos de guarda `0xbb8`/`0xc90`) e corpo/efeitos
  de `LevelManager.Init()`.
- **U5** — regiões completas de exceção e corpos completos
  (`complete_body_proven=false`).
- **U6** — internos do helper de init `0x1b886e8` e quais 4 tipos os GOT
  slots inicializam.
- **U7** — StopCoroutine / destruição do host / cancelamento; Dispose desta
  máquina é **não medido** (não se afirma que cancela ou não).
- **U8** — estrutura interna de Start/ctor/Dispose/get_Current/Reset além
  das declarações Cpp2IL.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — implementação de `get_IsEditor` (só o call site foi medido).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.

## Ressalvas para a revisão

- O contrato **ainda não passou por revisão independente** — o done deste
  filho depende dela (fila rev 1919: `attempts=[]`, `review=null`).
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato). Além disso, a certificação final
  depende de T024/T025 (U9).
- Se a coroutine for parada após o único yield, `LevelManager.Init()` nunca
  roda — consequência direta do grafo medido, não observada em execução.
