# Notas — T026/STATE_MACHINE/execute-next-frame (filho 1/6 do lote piloto)

Máquina: `<ExecuteNextFrameCoroutine>d__38`, typedef 629, token `0x02000277`, dono
`PazuCore.Utils`. Base: fila revisão 1918, main HEAD `c353c918`, filho em estado
`ready`. Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Reconciliação do trabalho anterior** — `result.json` pré-existente
   (19.279 bytes, SHA `f90b96c323d44afc43fd1a31b8c7f07386ad2bbb68f1d8823fc3439885d7ff5c`)
   é **idêntico** a `inputs/t026_next_frame.json` (mesmo SHA, comparado
   byte-a-byte via JSON). Nenhuma divergência.
2. **Censo de fluxo** — `flow-census/02000277.json` (SHA
   `4b206b1d291dce90a9be5fedef0972d87083b15b12016099ebb9447df14a25fb`) é idêntico a
   `inputs/census_02000277.json`. MoveNext: janela `0x1cbed54..0x1cbedc0`,
   108 bytes, 27 instruções alcançáveis, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`. O `.bin`
   (108 bytes, SHA `c5f87133fc4a51712fe5194261f4469db9c16d843c3dc8f6deba76540dd55ee5`)
   tem o SHA esperado. As arestas do censo confirmam de forma independente o
   despacho de MoveNext (`cmp #1` → `b.eq 0x1cbed90` para estado 1;
   `cbnz` → `0x1cbedb0` para qualquer outro estado → `return false`) e as
   3 chamadas: write barrier `0x1b88694` (0x1cbed80), `BLR` do delegate
   (0x1cbedac), helper nulo `0x1b88980` (0x1cbedbc).
3. **Disassemblies** — os 8 `.asm.txt` foram lidos e conferidos contra o
   manifesto e contra os comandos registrados no resultado anterior (SHAs
   coincidem): `factory`, `start`, `ctor`, `dispose` (um único `RET`),
   `move`, `generic_current`, `reset`, `current`. Destaques verificados:
   - `start.asm.txt`: a factory (`BL 0x1cb83f8` em `0x1cb3a6c`) roda **antes**
     do teste de host nulo (`cbz x19` em `0x1cb3a70`); host nulo → `BL
     0x1b88980` em `0x1cb3a88`; host não nulo → tail `B 0x3ccbf8c`
     (StartCoroutine) em `0x1cb3a84`.
   - `move.asm.txt`: `STR xzr,[x19,#0x18]!` em `0x1cbed6c` é pré-indexado
     (x19 passa a ser objeto+0x18); os `STUR [x19,#-8]` escrevem `state` em
     objeto+0x10. Estado −1 é gravado em `0x1cbed98` **antes** do `BLR`
     em `0x1cbedac`.
   - `reset.asm.txt`: constrói `NotSupportedException` (`BL 0x3359350` em
     `0x1cbede4`) e passa objeto + MethodInfo do Reset ao helper `0x1b8884c`
     (`BL` em `0x1cbedfc`).
4. **Cpp2IL** — `Utils.cs` (28.301 bytes, SHA
   `de7e1a8a2bca90b4dfcfa183b0eac8b7818c5c204989c07bfd246ef01e765431`,
   re-verificado): classe `d__38` nas linhas 336–340 (campos `<>1__state`
   0x10, `<>2__current` 0x18, `action` 0x20 — iguais aos offsets de
   metadata), `ExecuteNextFrame`/`ExecuteNextFrameCoroutine` nas linhas
   711–714 com `[IteratorStateMachine(typeof(<ExecuteNextFrameCoroutine>d__38))]`.
5. **Fila (rev 1918)** — registro do filho lido em `inputs/tasks.json`:
   estado `ready`, dependências `T001` + `T021/PAIR/b63661fa60c2-1ea14cf5829d`,
   2 attempts, `lease=null`, `review=null`. Lido apenas; não modificado.
6. **Scheduler** — `inputs/t026_scheduler.json`: identidades/guards/icalls dos
   wrappers Start/StopCoroutine medidos; semântica do engine não observada.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| 8 métodos, 3 campos, 5 calls, 8 janelas | `batch-01-pilot/execute-next-frame/result.json` (anterior) | `f90b96c3…` (19.279 B) |
| Mesmo conteúdo do produtor | `inputs/t026_next_frame.json` | `f90b96c3…` (idêntico) |
| MoveNext: 27 instr., 108 B, arestas, 3 calls | `batch-01-pilot/flow-census/02000277.json` + `.bin` | `4b206b1d…` / `c5f87133…` |
| Disassemblies dos 8 métodos | `batch-01-pilot/execute-next-frame/*.asm.txt` | ver manifesto (todos `verified=true`) |
| Classe/campos/métodos Cpp2IL | `batch-01-pilot/diffablecs/PazuCore/Utils.cs` | `de7e1a8a…` |
| Helpers fora da faixa gerenciada | `helpers-byte-exploration.json` | `ac14ebef…` |
| Ghidra: timeout 330 s, não OOM | `helpers-ghidra-attempt-2026-11-14.json` | `8fe1c76f…` |
| Wrappers Start/Stop, guards, icalls | `inputs/t026_scheduler.json` | `1fe20c4f…` |
| Estado ready, 2 attempts, review aceitou recorte | `inputs/tasks.json` (rev 1918) | lido, não modificado |
| Aceite do filho / escopo do piloto | `t026_proposed_tasks.json` | lido |
| Gate do pai (449 filhos, 1 ready) | `inputs/t026_acceptance.json` | lido |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`.

## O que foi reaproveitado do trabalho anterior

Tudo o que era verificável: as 8 transições anteriores, as 8 identidades de
método, os 3 offsets de campo, os 5 call sites, as 8 janelas de inspeção e
seus SHAs, os registros de `registration`, as notas de ordem de exceção e de
cancelamento — todos confirmados e carregados sem alteração. As 2 tentativas
anteriores (ciclo + tabela de 8 transições com revisão independente aceitando
o recorte e 16 testes; exploração byte-a-byte + tentativa Ghidra dos helpers)
foram reutilizadas como evidência, não refeitas.

## O que mudou em relação ao result.json pré-existente

1. **T0 — transição de entrada `ExecuteNextFrame` adicionada.** O resultado
   anterior trazia o comportamento de entrada só em prosa (no `.md`); a tabela
   não tinha linha própria, embora o aceite do filho exija a entrada
   StartCoroutine ligada a bytes/metadados. Agora há uma linha explícita com
   os 4 sites (`0x1cb3a6c`, `0x1cb3a70`, `0x1cb3a84`, `0x1cb3a88`) e a
   observação de que a factory aloca **antes** do teste de host nulo.
2. **Cross-check do censo de fluxo adicionado** (seção
   `flow_census_crosscheck`): confirmação independente do despacho e das
   3 chamadas de MoveNext; nenhuma transição nova surgiu dele.
3. **Seção `scheduler_boundary` adicionada**: identidade do wrapper
   StartCoroutine, guards, icall `StartCoroutineManaged2`, identidades dos
   overloads StopCoroutine/StopAllCoroutines como **conhecidos-porém-externos**,
   e o contrato documentado da Unity marcado explicitamente como referência,
   não como evidência de execução do APK.
4. **Unknowns expandidos de 5 para 9 itens (U1–U9)**, cada um com
   `what_would_resolve_it`.
5. **Seções novas**: `reconciliation` (veredito + o que mudou/não mudou),
   `divergences` (vazia — nenhuma encontrada), `evidence_provenance`,
   `external_inputs_absent`, `review_gate`.

Nenhuma afirmação anterior foi retratada; nenhuma transição, estado ou efeito
foi inventado.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U9)

- **U1** — helper `0x1b88980` (ação nula em MoveNext estado 1; host nulo na
  entrada). Fora da faixa de vaddr gerenciada; forma de tabela de
  dispatch/trampolim do runtime IL2CPP. Resolver exige índice mais amplo de
  código runtime/codegen não gerenciado.
- **U2** — helper `0x1b8884c` (caminho de exceção do Reset). Mesmo tipo de
  lacuna que U1; o "throw" do Reset é **inferido**, não certificado.
- **U3** — semântica do scheduler Unity (duração do `yield null`, retomada,
  pausa/timescale, destruição do host). Nenhuma medição de tempo/frame.
- **U4** — alvo, efeitos, exceções e thread do callback `Action`; nenhuma
  execução ou experimento de reentrância.
- **U5** — regiões completas de exceção e corpos completos dos 8 métodos
  (`complete_body_proven=false` em todas as janelas; `exception_edges_recovered=false`).
- **U6** — internos dos helpers de runtime (write barrier `0x1b88694`, init
  preguiçoso `0x1b886e8`, alocação `0x1b88970`, type-load `0x1b886fc`).
- **U7** — StopCoroutine / destruição do host / cancelamento como despacho do
  engine (Dispose sozinho não cancela — provado pelo `RET` único).
- **U8** — destino do iterador já alocado quando o host é nulo (vazamento/
  retenção) e o que o chamador observa se o helper retornar.
- **U9** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## Divergências encontradas

**Nenhuma.** Todos os cruzamentos bateram: resultado anterior == produtor,
censo do piloto == censo dos inputs, SHAs dos `.asm.txt` == manifesto ==
comandos do produtor, offsets Cpp2IL == offsets de metadata.

## Ressalvas para a revisão

- O arquivo de revisão independente anterior
  (`reports/recon/t026_next_frame_review.json`, SHA
  `1a28b22950d3d6250a3a371d3e3ca3aa19232d4603f66db58cb1b1a06f45e84e`)
  é citado no registro da fila, mas **não está presente nos inputs locais**;
  foi citado a partir da fila, não relido. As adições desta rodada (T0,
  census cross-check, scheduler_boundary, unknowns expandidos) **ainda não
  passaram por revisão independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  retomada, parada e destruição do host vivem fora deste recorte
  (ver `scheduler_boundary` no contrato).

## fix-up 2026-12-11

Correções estreitas aplicadas ao `result.json` após a revisão independente
(`review/review_pilot_t026.json`, veredito REJECT — 3 divergências). Cada valor
foi re-medido por conta própria na fonte citada; nada além do apontado foi
alterado (nenhuma transição retrabalhada, nenhuma ordem mudada, nenhuma
afirmação nova).

1. **Linhas dos campos em `Utils.cs`** — `fields[].cpp2il_confirmation`:
   - `<>1__state`: linha 337 → **338**
   - `<>2__current`: linha 338 → **339**
   - `action`: linha 339 → **340**
   - Medido em: `batch-01-pilot/diffablecs/PazuCore/Utils.cs`, contagem direta
     de linhas — 336 = declaração da classe
     `<ExecuteNextFrameCoroutine>d__38`, 337 = `{`, 338 = `<>1__state`,
     339 = `<>2__current`, 340 = `action`.
2. **Nota T8, endereços do GOT** — `transitions[T8].note`:
   - "adrp/ldr 0x1cbedec/0x1cbedf0, BL 0x1b886fc at 0x1cbedf4" →
     **"adrp/ldr 0x1cbede8/0x1cbedec, BL 0x1b886fc at 0x1cbedf0"**
   - Medido em: `batch-01-pilot/execute-next-frame/reset.asm.txt` —
     adrp em `0x1cbede8`, ldr em `0x1cbedec`, BL `0x1b886fc` em `0x1cbedf0`;
     `0x1cbedf4` é `mov x1, x0`. Os `evidence_sites` (`0x1cbede4`,
     `0x1cbedfc`) e o resultado `INFERRED_throw` estavam certos e **não**
     foram tocados.
3. **U2, contagem de branches** — `unknowns[U2].evidence`:
   - "four unconditional B branches" → **"six unconditional B branches"**
   - Medido em: `batch-01-pilot/execute-next-frame/helpers-byte-exploration.json`,
     seção `0x1b8884c_reset_exception_helper`, lista `words` recontada:
     seis B decodificados — `0x1b88858`, `0x1b8885c`, `0x1b88860`,
     `0x1b88864`, `0x1b88868`, `0x1b8886c` (alvos `0x1ba609c`, `0x1bbd2d8`,
     `0x1bd88ec`, `0x1bd8618`, `0x1bd8b3c`, `0x1bd8b44`).

**Divergência conhecida do insumo (não alterada):** a prosa do próprio arquivo
de evidência `helpers-byte-exploration.json` continua dizendo "four
consecutive unconditional B branches (+0xc..+0x20)" em `structure_observed` e
"the four at 0x1b8884c" em `not_resolved`, embora sua lista de `words` tenha
seis B. O arquivo de evidência pré-existente **não** foi reescrito, conforme a
regra do fix-up; só o contrato (`result.json`) foi corrigido para "six".
