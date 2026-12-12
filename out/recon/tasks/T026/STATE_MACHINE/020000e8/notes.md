# Notas — T026/STATE_MACHINE/020000e8 (filho 3/6 do lote piloto)

Máquina: `<Enumerate>d__10`, typedef 230, token `0x020000e8`,
dono `Poly2Tri.Utility.FixedArray3`1`. Base: fila revisão 1918, main HEAD
`c353c918`, filho em estado `pending`, disposição
`unresolved_scope_pending`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

**Este filho é um REGISTRO DE SLOT NULO documentado, não um contrato de
lifecycle.** Não há bytes de MoveNext para certificar: o censo diz
`unresolved_pointer`, 0 bytes, 0 instruções, `vaddr: null`, e não existe
`.bin` para este filho no manifesto do piloto. Nenhum estado, transição,
efeito ou endereço de MoveNext foi inventado.

## O que foi medido (nesta rodada)

1. **Censo do slot** — `batch-01-pilot/flow-census/020000e8.json` (819 bytes,
   SHA `cf16fd9cfb1bc49a83f931d2d5bbb70af9d4453699c3eaea3628acee3263771f`,
   re-verificado): status `unresolved_pointer`, `semantic_completion:
   false`, `can_accept_machine: false`. Método MoveNext: `method_definition_index`
   2009, token `0x060007da`, rid 2010, slot 8, flags 481, `generic_container_index`
   4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: null`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Motivo registrado:
   "MethodSpec/generic/native mapping required; no bytes fabricated."
   O manifesto do piloto confirma que **não há `.bin`** para este filho
   (diferente de 02000277/02000278, que têm `.bin`).
2. **Censo global** — `inputs/t026_flow_census.json` (SHA
   `f1cdf5e525fde533a974be72e6ad32aa5e3300bbfb13950a8d95fe7f3b5c3e56`):
   a entrada de `0x020000e8` bate exatamente com o arquivo do slot (mesmo
   status, 0 bytes, 0 instruções, mesmo SHA). Contagens globais: 445
   `bounded_flow_only`, **4 `unresolved_pointer`** — este filho é um dos 4.
3. **.cs do dono — EXISTE e foi lido** — `batch-01-pilot/diffablecs/Poly2Tri/Utility/FixedArray3`1.cs`
   (2.122 bytes, SHA `ab3a18c7b510425c5ccfdce7fb097e83f6c01456a4563021236737a7ec2e7d6f`,
   re-verificado; estava entre os 4 `.cs` do piloto, **nenhum download
   foi necessário**). O que ele mostra:
   - Classe `private sealed class <Enumerate>d__10 : IEnumerable<T>, IEnumerable, IEnumerator<T>, IEnumerator, IDisposable` (linhas 7–51).
   - Campos: `<>1__state`, `<>2__current`, `<>l__initialThreadId`,
     `<>4__this`, `<>3__<>4__this`, `<i>5__2` — **todos com
     `//Field offset: 0x0`**, i.e. offsets não recuperados (ver U5).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 31), `.ctor`
     (29), `Dispose` (49), `Reset` (46), ambos os `get_Current` (37, 43),
     ambos os `GetEnumerator` (34, 40).
   - `Enumerate()` (linhas 69–70) com
     `[IteratorStateMachine(typeof(<Enumerate>d__10))]`; `GetEnumerator()`
     do struct nas linhas 74 e 80.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de yield, nenhum comportamento de término/erro/
     cancelamento/Dispose/Current/Reset, nenhum offset de campo, nenhum
     byte de factory/ctor, nenhuma evidência de que algo no jogo enumere
     esta máquina.
4. **Alternativas genéricas registradas** — `inputs/t026_generic_machines.json`
   (SHA `19c2e27b2761444b5680618edfb21940e26b225337c2e32e32a2c81be964f042`),
   registro 1 de 4: identidade idêntica à do método do censo (def idx 2009,
   token `0x060007da`, `<Enumerate>d__10`, type idx 230). **3 MethodSpecs
   para este filho** (1314, 1322, 1330; vaddrs `0xc19518`, `0xc19578`,
   `0xc195d8`; class instantiations 198, 62, 5377) com alvos registrados
   `0x272023c` (124 B), `0x2720408` (132 B), `0x27205fc` (516 B), slots de
   ponteiro `0x403f3d8`, `0x403f418`, `0x403f458`. `direct_method_pointer_still_unresolved: true`.
   Os outros 3 alvos do arquivo (`0x2723784`, `0x2723aac`, `0x287aa20`)
   pertencem aos irmãos nulos 02000143, 02000144 e 020013cf — mapeamento
   confirmado nos arquivos de censo deles (def idx 2936, 2942, 28842).
   **As janelas `.bin`/`.json` genéricas NÃO estavam presentes localmente**
   (`/home/c1c3ru/avtrwolrdcraft/out/recon/t026-generic-machines/` não
   existe aqui) e **não foram baixadas, re-verificadas nem desmontadas**
   nesta rodada — só os SHAs registrados no arquivo são citados.
5. **Fila (rev 1918)** — registro do filho lido em `inputs/tasks.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "No explicit scope exclusion
   established; resolve ownership/reachability/dependencies before closure."
   Lido apenas; não modificado.
6. **Especificação proposta** — `t026_proposed_tasks.json` (SHA
   `60d8cd7ae6002d089b1ffd32b353bc1079635ae18c3880478fcb9fa13c59d88e`):
   aceite do filho, `allowed_paths`
   (`out/recon/tasks/T026/STATE_MACHINE/020000e8/**`), `outputs`
   (`result.json`), `evidence.flow_census` (SHA `cf16fd9c…`, bytes 0),
   `owner_cs` (caminho DiffableCs), `external_inputs_missing` (3 arquivos
   il2cpp, 404 on main), `pilot_coverage: null`, `batch: 0`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Slot nulo: status, 0 B, 0 instr., vaddr null, método | `batch-01-pilot/flow-census/020000e8.json` | `cf16fd9c…` |
| Sem `.bin` para este filho | `batch-01-pilot/manifest.json` | lido |
| Classe/campos/métodos Cpp2IL, linhas | `batch-01-pilot/diffablecs/Poly2Tri/Utility/FixedArray3`1.cs` | `ab3a18c7…` |
| 3 MethodSpecs + 3 alvos + caveat de não-substituição | `inputs/t026_generic_machines.json` | `19c2e27b…` |
| Entrada do censo global (bate com o slot) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Contexto de inventário (sem entrada por filho) | `inputs/t026_inventory.json` | `358d6a04…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918) | lido, não modificado |
| Aceite do filho / escopo do piloto | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Irmãos nulos 02000143/02000144/020013cf | `batch-01-pilot/flow-census/02000143.json`, `02000144.json`, `020013cf.json` | lidos |
| Formato do registro (modelo) | `pilot-results/02000278/result.json` + `notes.md` (filho 2) e `pilot-results/execute-next-frame/result.json` (filho 1) | `ffb6155a…` / `f90b96c3…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Dos 4 `input_refs` da fila,
`T032/coroutines.jsonl`, `RECON_COROUTINES.md` e
`loading_fade_contract.json` também não estão presentes localmente e não
foram usados; `AVATAR_WORLD_MASTER_PLAN.md` está presente em `inputs/`
mas **não foi consultado nem usado** — nada acrescenta a um slot sem bytes.

## As alternativas genéricas e por que não substituem o slot

As 3 alternativas registradas (`0x272023c`, `0x2720408`, `0x27205fc`) são
**registros estáticos** de MethodSpecs do mesmo MethodDef 2009, cada um com
uma class instantiation diferente (198, 62, 5377) e dados brutos de
`Il2CppType` (type codes `0x2`, `0x1c`, `0x11`) sem mapeamento provado para
TypeDef. Cada linha carrega a classificação
`STATIC_registered_generic_alternative_not_runtime_selection`, e o próprio
arquivo-fonte impõe os limites: "Generic registrations do not prove concrete
runtime usage, requested type selection, complete bodies or generic-sharing
correctness." Além disso:

- O ponteiro direto do método **continua sem resolução**
  (`direct_method_pointer_still_unresolved: true`).
- Nenhuma das 3 janelas tem corpo completo provado
  (`complete_body_proven: false` nas três; limites são "operational
  inspection bound, not full body proof").
- Nenhuma janela foi baixada, re-verificada ou desmontada nesta rodada.
- Nada prova qual instantiation (se alguma) é a seleção em runtime para um
  dado `FixedArray3<T>`, nem que há generic sharing correto.

Por isso o aceite documentado deste filho é só **documentação do slot +
alternativas**, e o `result.json` deixa explícito que as alternativas não
substituem o slot nem certificam generic sharing. Usá-las como contrato de
lifecycle seria fabricar semântica onde não há bytes de MoveNext.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — corpo e endereço de MoveNext (ponteiro direto nulo; 0 bytes).
  Resolve com: índice de metadados/codegen (`metadata_methods.jsonl` +
  `libil2cpp.so` + `global-metadata.dat`, só no PC/Drive do usuário).
- **U2** — qual instantiation genérica (se alguma) é a seleção em runtime;
  dados de tipo são `Il2CppType` brutos sem mapeamento provado para TypeDef.
  Resolve com: mapeamento MethodSpec/genérico/nativo + observação em runtime.
- **U3** — todo o comportamento de lifecycle: entrada, estados, yields,
  término, erro, cancelamento, Dispose, Current, Reset, efeitos. Nada sobre
  a ordem de iteração dos 3 elementos (Item0/Item1/Item2) foi medido.
- **U4** — entrada/factory/ctor: `Enumerate()` tem o atributo
  `[IteratorStateMachine]`, mas não há bytes de factory/ctor/wrapper; a
  função de início sozinha não certificaria a coroutine mesmo se medida.
- **U5** — layout de campos: todos os offsets no `.cs` são `0x0`
  (não recuperados); a duplicação `<>4__this` / `<>3__<>4__this` não tem
  explicação na evidência. Resolve com: tabela de campos de metadados
  (TypeDef 230).
- **U6 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (ambos blockers do aceite do pai, "Parent prerequisite not
  accepted"); T022/T023 não examinados nesta rodada. A certificação final
  depende deles; o trabalho delimitado **não** esperou a conclusão deles.
- **U7** — fronteira scheduler/Unity: esta máquina é um enumerador
  `IEnumerable<T>` gerado pelo compilador, não uma coroutine Unity medida;
  nenhuma evidência de que algo no jogo a enumere, em que timing, ou o que
  acontece em parada/destruição do host. Nenhuma afirmação de que seja uma
  coroutine Unity foi feita.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o slot

1. Índice de metadados/codegen que mapeie MethodDef 2009 (token
   `0x060007da`, rid 2010, slot 8) para um endereço nativo — exige
   `metadata_methods.jsonl`, `global-metadata.dat` e `libil2cpp.so`,
   hoje 404 no main, só no PC/Drive do usuário.
2. Com o endereço recuperado: desassembly de faixa estreita do corpo de
   MoveNext e das janelas irmãs (ctor, Dispose, ambos os Current, ambos os
   GetEnumerator, Reset) para construir a tabela de transições que o aceite
   do pai exige.
3. Para a questão genérica: o mapeamento MethodSpec/genérico/nativo que
   prove qual dos 3 alvos registrados (se algum) é a seleção em runtime
   para uma instanciação concreta de `FixedArray3<T>`, e se há generic
   sharing — os registros estáticos sozinhos não provam isso.
4. Revisão independente deste registro, e depois do futuro contrato
   completo, antes que o filho possa ser marcado como done.

## Divergências encontradas

**Nenhuma.** Todos os cruzamentos bateram: censo do slot == entrada do
censo global (status, 0 bytes, 0 instruções, SHA); fila == especificação
proposta (id, dono, máquina, token, dependências, aceite); identidade do
registro 1 de `t026_generic_machines.json` == identidade do método do
censo (def idx 2009, token `0x060007da`, type idx 230); `.cs` do dono ==
dono/máquina do censo e da fila. Duas ressalvas de leitura do Cpp2IL foram
registradas como caveats (não como divergências): o struct aparece como
`FixedArray3` sem o sufixo de aridade `` `1 ``, e todos os offsets de campo
são `0x0` (não recuperados).

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele documenta o
  slot nulo, não certifica lifecycle. Qualquer leitura futura que trate as
  alternativas genéricas como substituto do slot ou como prova de generic
  sharing contradiz a evidência registrada aqui.
