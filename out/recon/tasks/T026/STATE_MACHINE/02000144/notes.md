# Notas — T026/STATE_MACHINE/02000144 (filho 5/6 do lote piloto)

Máquina: `<ForEachTaskNonLinear>d__19`1`, typedef 322, token `0x02000144`,
dono `SimpleUI.Scheduler`. Base: fila revisão 1918, main HEAD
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

1. **Censo do slot** — `batch-01-pilot/flow-census/02000144.json` (833 bytes,
   SHA `68f454243290a9712204ca419f2324455e3175e2748c24578840f52690350ab6`,
   re-verificado): status `unresolved_pointer`, `semantic_completion:
   false`, `can_accept_machine: false`. Método MoveNext: `method_definition_index`
   2942, token `0x06000b7f`, rid 2943, slot 6, flags 481, `generic_container_index`
   4294967295, `implementation_flags` 0, `parameter_count` 0, `vaddr: null`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Motivo registrado:
   "MethodSpec/generic/native mapping required; no bytes fabricated."
   O manifesto do piloto confirma que **não há `.bin`** para este filho
   (diferente de 02000277/02000278, que têm `.bin`).
2. **Censo global** — `inputs/t026_flow_census.json` (SHA
   `f1cdf5e525fde533a974be72e6ad32aa5e3300bbfb13950a8d95fe7f3b5c3e56`):
   a entrada de `0x02000144` bate exatamente com o arquivo do slot (mesmo
   status, 0 bytes, 0 instruções, mesmo SHA). Contagens globais: 445
   `bounded_flow_only`, **4 `unresolved_pointer`** — este filho é um dos 4.
3. **.cs do dono — EXISTE e foi lido** — `batch-01-pilot/diffablecs/SimpleUI/Scheduler.cs`
   (11.151 bytes, SHA `cf8a6dd582aeddcbee38118a6b5c216bdb5ca844ad98de6c2ee348252c8a516f`,
   re-verificado; estava entre os 4 `.cs` do piloto, **nenhum download
   foi necessário**). O que ele mostra:
   - Classe `private sealed class <ForEachTaskNonLinear>d__19 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 132–172).
   - Campos: `<>1__state`, `<>2__current`, `elements` (`IList<T>`),
     `interpolation` (`AnimationCurve`), `averageTime` (`float`),
     `task` (`Action<T>`), `OnFinished` (`Action`), `<i>5__2`,
     `<elementsCount>5__3` — **todos com `//Field offset: 0x0`**, i.e.
     offsets não recuperados (ver U5).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 159), `.ctor`
     (157), `Dispose` (171), `Reset` (168), ambos os `get_Current` (162,
     165), ambas as propriedades `Current` (144, 150).
   - `ForEachTaskNonLinear()` (linhas 331–332) com
     `[IteratorStateMachine(typeof(<ForEachTaskNonLinear>d__19`1))]`, assinatura
     `(IList<T> elements, Action<T> task, AnimationCurve interpolation, float averageTime, Action OnFinished = null)`;
     os overloads públicos `DoForeach` (linhas 302, 304) retornam
     `Coroutine` e também têm corpo vazio — o overload da linha 304 é o
     de `AnimationCurve customStagger`, que corresponde a esta máquina
     não-linear.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
     (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de iteração, nenhum comportamento de término/erro/
     cancelamento/Dispose/Current/Reset, nenhum offset de campo, nenhum
     byte de factory/ctor, nenhuma evidência de que algo no jogo execute
     esta máquina.
4. **Alternativa genérica registrada** — `inputs/t026_generic_machines.json`
   (SHA `19c2e27b2761444b5680618edfb21940e26b225337c2e32e32a2c81be964f042`),
   registro 3 de 4: identidade idêntica à do método do censo (def idx 2942,
   token `0x06000b7f`, `<ForEachTaskNonLinear>d__19`1`, type idx 322).
   **1 MethodSpec para este filho** (1412; vaddr `0xc199b0`; class
   instantiation 5377; argumento `Il2CppType` bruto: pointer `0x43c60a8`,
   type code `0x11`, data `0x41d9`, bits `0x110000`) com alvo registrado
   `0x2723aac` (812 B, janela de inspeção até `0x2723dd8`, slot de ponteiro
   `0x403f6a8`, linha de registro 1119, row `[1412, 1120, 9359, -1]`).
   `direct_method_pointer_still_unresolved: true`.
   Os outros 5 alvos do arquivo (`0x272023c`, `0x2720408`, `0x27205fc`,
   `0x2723784`, `0x287aa20`) pertencem aos irmãos nulos 020000e8 (3 alvos),
   02000143 e 020013cf — mapeamento confirmado pelas identidades de registro
   do próprio arquivo (def idx 2009, 2936, 28842).
   **A janela `.bin`/`.json` genérica NÃO estava presente localmente**
   (`/home/c1c3ru/avtrwolrdcraft/out/recon/t026-generic-machines/` não
   existe aqui) e **não foi baixada, re-verificada nem desmontada**
   nesta rodada — só os SHAs registrados no arquivo são citados.
5. **Fila (rev 1918)** — registro do filho lido em `inputs/tasks.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "No explicit scope exclusion
   established; resolve ownership/reachability/dependencies before closure."
   Lido apenas; não modificado.
6. **Especificação proposta** — `t026_proposed_tasks.json` (SHA
   `60d8cd7ae6002d089b1ffd32b353bc1079635ae18c3880478fcb9fa13c59d88e`):
   aceite do filho, `allowed_paths`
   (`out/recon/tasks/T026/STATE_MACHINE/02000144/**`), `outputs`
   (`result.json`), `evidence.flow_census` (SHA `68f45424…`, bytes 0),
   `owner_cs` (caminho DiffableCs), `external_inputs_missing` (3 arquivos
   il2cpp, 404 on main), `pilot_coverage: null`, `batch: 0`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Slot nulo: status, 0 B, 0 instr., vaddr null, método | `batch-01-pilot/flow-census/02000144.json` | `68f45424…` |
| Sem `.bin` para este filho | `batch-01-pilot/manifest.json` | lido |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `batch-01-pilot/diffablecs/SimpleUI/Scheduler.cs` | `cf8a6dd5…` |
| 1 MethodSpec + 1 alvo + caveat de não-substituição | `inputs/t026_generic_machines.json` | `19c2e27b…` |
| Entrada do censo global (bate com o slot) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Contexto de inventário (sem entrada por filho) | `inputs/t026_inventory.json` | `358d6a04…` |
| Estado pending, deps T022–T025, 0 attempts | `inputs/tasks.json` (rev 1918) | `9a5a2c2f…` |
| Aceite do filho / escopo do piloto | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Irmãos nulos 020000e8/02000143/020013cf | `batch-01-pilot/flow-census/020000e8.json`, `02000143.json`, `020013cf.json` | lidos |
| Formato do registro (modelo) | `pilot-results/02000143/result.json` + `notes.md` (filho 4) e `pilot-results/020000e8/result.json` + `notes.md` (filho 3) | `6babfc39…` / `cf16fd9c…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Dos 7 `input_refs` da fila,
`T032/coroutines.jsonl`, `RECON_COROUTINES.md` e
`loading_fade_contract.json` também não estão presentes localmente e não
foram usados; `AVATAR_WORLD_MASTER_PLAN.md` está presente em `inputs/`
mas **não foi consultado nem usado** — nada acrescenta a um slot sem bytes.

## A alternativa genérica e por que não substitui o slot

O único alvo registrado (`0x2723aac`) é um **registro estático** de um
MethodSpec do mesmo MethodDef 2942, com uma class instantiation (5377) e
dados brutos de `Il2CppType` (type code `0x11`, data `0x41d9`) sem
mapeamento provado para TypeDef. A linha carrega a classificação
`STATIC_registered_generic_alternative_not_runtime_selection`, e o próprio
arquivo-fonte impõe os limites: "Generic registrations do not prove concrete
runtime usage, requested type selection, complete bodies or generic-sharing
correctness." Além disso:

- O ponteiro direto do método **continua sem resolução**
  (`direct_method_pointer_still_unresolved: true`).
- A janela não tem corpo completo provado
  (`complete_body_proven: false`; limite é "operational inspection bound,
  not full body proof").
- A janela não foi baixada, re-verificada ou desmontada nesta rodada.
- Nada prova qual instantiation (se alguma) é a seleção em runtime para um
  dado `ForEachTaskNonLinear<T>`, nem que há generic sharing correto.

Por isso o aceite documentado deste filho é só **documentação do slot +
alternativa**, e o `result.json` deixa explícito que a alternativa não
substitui o slot nem certifica generic sharing. Usá-la como contrato de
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
  a ordem de iteração da lista, a invocação da task por elemento, o stagger
  não-linear (`AnimationCurve` interpolation, `averageTime`) ou o callback
  `OnFinished` foi medido.
- **U4** — entrada/factory/ctor: `ForEachTaskNonLinear()` tem o atributo
  `[IteratorStateMachine]`, mas o corpo é vazio, não há bytes de
  factory/ctor/wrapper e não há `StartCoroutine` no arquivo; a função de
  início sozinha não certificaria a coroutine mesmo se medida.
- **U5** — layout de campos: todos os offsets no `.cs` são `0x0`
  (não recuperados); papéis de `<i>5__2` e `<elementsCount>5__3` não
  medidos. Resolve com: tabela de campos de metadados (TypeDef 322).
- **U6 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (ambos blockers do aceite do pai, "Parent prerequisite not
  accepted"); T022/T023 não examinados nesta rodada. A certificação final
  depende deles; o trabalho delimitado **não** esperou a conclusão deles.
- **U7** — fronteira scheduler/Unity: esta máquina é um enumerador
  `IEnumerator<Object>` gerado pelo compilador; `Scheduler` é um
  `UnitySingleton<Scheduler>`, mas não há evidência de que algo no jogo
  execute esta máquina, em que timing, ou o que acontece em
  parada/destruição do host. Nenhuma afirmação de que seja uma coroutine
  Unity em execução foi feita.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o slot

1. Índice de metadados/codegen que mapeie MethodDef 2942 (token
   `0x06000b7f`, rid 2943, slot 6) para um endereço nativo — exige
   `metadata_methods.jsonl`, `global-metadata.dat` e `libil2cpp.so`,
   hoje 404 no main, só no PC/Drive do usuário.
2. Com o endereço recuperado: desassembly de faixa estreita do corpo de
   MoveNext e das janelas irmãs (ctor, Dispose, ambos os Current, Reset)
   para construir a tabela de transições que o aceite do pai exige.
3. Para a questão genérica: o mapeamento MethodSpec/genérico/nativo que
   prove se o alvo registrado (`0x2723aac`) é a seleção em runtime para
   uma instanciação concreta de `ForEachTaskNonLinear<T>`, e se há generic
   sharing — o registro estático sozinho não prova isso.
4. Revisão independente deste registro, e depois do futuro contrato
   completo, antes que o filho possa ser marcado como done.

## Divergências encontradas

**Nenhuma.** Todos os cruzamentos bateram: censo do slot == entrada do
censo global (status, 0 bytes, 0 instruções, SHA); fila == especificação
proposta (id, dono, máquina, token, dependências, aceite); identidade do
registro 3 de `t026_generic_machines.json` == identidade do método do
censo (def idx 2942, token `0x06000b7f`, type idx 322); `.cs` do dono ==
dono/máquina do censo e da fila. Duas ressalvas de leitura do Cpp2IL foram
registradas como caveats (não como divergências): a classe aparece como
`<ForEachTaskNonLinear>d__19` sem o sufixo de aridade `` `1 `` na declaração
(linha 132) mas o ctor mostra `<ForEachTaskNonLinear>d__19`1` (linha 157),
e todos os offsets de campo são `0x0` (não recuperados). Uma ressalva de
fonte: o `inputs/t026_acceptance.json` traz `queue_revision: 60` (snapshot
antigo); a revisão viva 1918 foi tomada de `inputs/tasks.json`, não dele.

## Ressalvas para a revisão

- A fila tem `attempts=[]`, `review=null` para este filho. Este registro
  **ainda não passou por revisão independente** — o done deste filho
  depende dela, e o aceite do pai (T026) continua bloqueado por T024/T025
  e pelos demais blockers.
- O aceite do pai **não** está atendido por este registro: ele documenta o
  slot nulo, não certifica lifecycle. Qualquer leitura futura que trate a
  alternativa genérica como substituto do slot ou como prova de generic
  sharing contradiz a evidência registrada aqui.
