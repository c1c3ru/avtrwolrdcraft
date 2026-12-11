# Notas — T026/STATE_MACHINE/020013cf (filho 6/6 do lote piloto)

Máquina: `<WaitForObjects>d__6`1`, typedef 5069, token `0x020013cf`,
dono `PWC.QA.Autoplay.QAAutoPlayUtils`. Base: fila revisão 1918, main HEAD
`c353c918`, filho em estado `pending`, disposição
`excluded_reimplementation_scope_only`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no
GitHub, nenhuma alteração na fila, nenhum clone, nenhum script do repo
executado.

**Este filho é um REGISTRO DE SLOT NULO documentado, não um contrato de
lifecycle.** Não há bytes de MoveNext para certificar: o censo diz
`unresolved_pointer`, 0 bytes, 0 instruções, `vaddr: null`, e não existe
`.bin` para este filho no manifesto do piloto. Nenhum estado, transição,
efeito ou endereço de MoveNext foi inventado. É a última das 4 máquinas de
ponteiro nulo do piloto (020000e8, 02000143, 02000144, 020013cf).

## O que foi medido (nesta rodada)

1. **Censo do slot** — `batch-01-pilot/flow-census/020013cf.json` (848 bytes,
   SHA `75a177c475375349d4cb5ba112220d281dfab60636e81887daef2e39ec4340db`,
   re-verificado): status `unresolved_pointer`, `semantic_completion:
   false`, `can_accept_machine: false`, `scope_disposition:
   excluded_reimplementation_scope_only`. Método MoveNext:
   `method_definition_index` 28842, token `0x060070ab`, rid 28843, slot 6,
   flags 481, `generic_container_index` 4294967295,
   `implementation_flags` 0, `parameter_count` 0, `vaddr: null`,
   `body_status: UNKNOWN_not_recovered_by_inventory`. Motivo registrado:
   "MethodSpec/generic/native mapping required; no bytes fabricated."
   O manifesto do piloto confirma que **não há `.bin`** para este filho
   (diferente de 02000277/02000278, que têm `.bin`).
2. **Censo global** — `inputs/t026_flow_census.json` (SHA
   `f1cdf5e525fde533a974be72e6ad32aa5e3300bbfb13950a8d95fe7f3b5c3e56`):
   a entrada de `0x020013cf` bate exatamente com o arquivo do slot (mesmo
   status, 0 bytes, 0 instruções, mesmo SHA). Contagens globais: 445
   `bounded_flow_only`, **4 `unresolved_pointer`** — este filho é um dos 4.
3. **.cs do dono — EXISTE e foi lido** — `batch-01-pilot/diffablecs/PWC/QA/Autoplay/QAAutoPlayUtils.cs`
   (12.318 bytes, SHA `4736b274fb8fde52be6a133584f3e086fbcc370cc884236cd4fad9d967410e71`,
   re-verificado; estava entre os 4 `.cs` do piloto, **nenhum download
   foi necessário**). O que ele mostra:
   - Classe `private sealed class <WaitForObjects>d__6 : IEnumerator<Object>, IEnumerator, IDisposable` (linhas 347–383).
   - Campos: `<>1__state` (`int`), `<>2__current` (`object`), `onComplete`
     (`Action<T[]>`), `<safeTimer>5__2` (`float`) — **todos com
     `//Field offset: 0x0`**, i.e. offsets não recuperados (ver U5).
   - Métodos com corpo vazio no Cpp2IL: `MoveNext()` (linha 369), `.ctor`
     (367), `Dispose` (381), `Reset` (378), ambos os `get_Current` (372,
     375), ambas as propriedades `Current` (354, 360).
   - `WaitForObjects()` (linhas 431–432) com
     `[IteratorStateMachine(typeof(<WaitForObjects>d__6`1))]`, assinatura
     `public static IEnumerator WaitForObjects(Action<T[]> onComplete)`.
   - Constante `SAFE_TIMER_LIMIT = 1` (linha 386) — registrada **só como
     nome**; nenhum byte liga a constante ao campo `<safeTimer>5__2`,
     nenhum limiar, timeout ou condição de espera foi medido.
   - **Nenhuma menção a `StartCoroutine`/`StopCoroutine` em todo o arquivo**
     (grep: 0 ocorrências) — nada mostra como, ou se, a máquina é acionada.
   - O que ele **não** mostra: nenhum byte de MoveNext, nenhum valor de
     estado, nenhuma ordem de espera, nenhum comportamento de término/erro/
     cancelamento/Dispose/Current/Reset, nenhum offset de campo, nenhum
     byte de factory/ctor, nenhuma evidência de que algo no jogo execute
     esta máquina.
4. **Alternativa genérica registrada** — `inputs/t026_generic_machines.json`
   (SHA `19c2e27b2761444b5680618edfb21940e26b225337c2e32e32a2c81be964f042`),
   registro 4 de 4: identidade idêntica à do método do censo (def idx 28842,
   token `0x060070ab`, `<WaitForObjects>d__6`1`, type idx 5069).
   **1 MethodSpec para este filho** (2006; vaddr `0xc1b588`; class
   instantiation 62; argumento `Il2CppType` bruto: pointer `0x437f968`,
   type code `0x1c`, data `0x1a36`, bits `0x1c0000`) com alvo registrado
   `0x287aa20` (308 B, janela de inspeção até `0x287ab54`, slot de ponteiro
   `0x40406e0`, linha de registro 1638, row `[2006, 1639, 9359, -1]`).
   `direct_method_pointer_still_unresolved: true`.
   Os outros 5 alvos do arquivo (`0x272023c`, `0x2720408`, `0x27205fc`,
   `0x2723784`, `0x2723aac`) pertencem aos irmãos nulos 020000e8 (3 alvos),
   02000143 e 02000144 — mapeamento confirmado pelas identidades de registro
   do próprio arquivo (def idx 2009, 2936, 2942).
   **A janela `.bin`/`.json` genérica NÃO estava presente localmente**
   (`/home/c1c3ru/avtrwolrdcraft/out/recon/t026-generic-machines/` não
   existe aqui) e **não foi baixada, re-verificada nem desmontada**
   nesta rodada — só os SHAs registrados no arquivo são citados.
5. **Fila (rev 1918)** — registro do filho lido em `inputs/tasks.json`:
   estado `pending`, dependências `T022/T023/T024/T025`, 0 attempts,
   `lease=null`, `review=null`, `scope.reason`: "Existing explicit
   QA/automation/lobby exclusion; retain inventory and review dependencies."
   Lido apenas; não modificado.
6. **Inventário** — `inputs/t026_inventory.json` (SHA
   `358d6a046ae62461b5c8d45eef4d188572b6d417f351fd44ffced7ab338aec7a`)
   **tem** entrada para este filho (typedef 5069, dono
   `PWC.QA.Autoplay.QAAutoPlayUtils`, nome `<WaitForObjects>d__6`1`,
   kind `enumerator_metadata_interface`, `scope_disposition:
   excluded_reimplementation_scope_only`) — bate com a fila e o censo.
   Contexto mais amplo: 449 tipos de máquina de interface, 458 eventos,
   1147 candidatos a closure.
7. **Especificação proposta** — `t026_proposed_tasks.json` (SHA
   `60d8cd7ae6002d089b1ffd32b353bc1079635ae18c3880478fcb9fa13c59d88e`):
   aceite do filho, `allowed_paths`
   (`out/recon/tasks/T026/STATE_MACHINE/020013cf/**`), `outputs`
   (`result.json`), `evidence.flow_census` (SHA `75a177c4…`, bytes 0),
   `owner_cs` (caminho DiffableCs), `external_inputs_missing` (3 arquivos
   il2cpp, 404 on main), `pilot_coverage: null`, `batch: 0`.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| Slot nulo: status, 0 B, 0 instr., vaddr null, método | `batch-01-pilot/flow-census/020013cf.json` | `75a177c4…` |
| Sem `.bin` para este filho | `batch-01-pilot/manifest.json` | `3d1e0783…` |
| Classe/campos/métodos Cpp2IL, linhas; ausência de StartCoroutine | `batch-01-pilot/diffablecs/PWC/QA/Autoplay/QAAutoPlayUtils.cs` | `4736b274…` |
| 1 MethodSpec + 1 alvo + caveat de não-substituição | `inputs/t026_generic_machines.json` | `19c2e27b…` |
| Entrada do censo global (bate com o slot) | `inputs/t026_flow_census.json` | `f1cdf5e5…` |
| Gate do pai (449 filhos, 1 ready; blockers T024/T025) | `inputs/t026_acceptance.json` | `004ec6e2…` |
| Entrada de inventário por filho (bate com fila/censo) | `inputs/t026_inventory.json` | `358d6a04…` |
| Estado pending, deps T022–T025, 0 attempts, exclusão registrada | `inputs/tasks.json` (rev 1918) | `9a5a2c2f…` |
| Aceite do filho / escopo do piloto | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Irmãos nulos 020000e8/02000143/02000144 | `batch-01-pilot/flow-census/020000e8.json`, `02000143.json`, `02000144.json` | lidos |
| Formato do registro (modelo) | `pilot-results/02000144/result.json` + `notes.md` (filho 5), `pilot-results/02000143/result.json` + `notes.md` (filho 4) e `pilot-results/020000e8/result.json` + `notes.md` (filho 3) | `68f45424…` / `6babfc39…` / `cf16fd9c…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Dos 7 `input_refs` da fila,
`T032/coroutines.jsonl`, `RECON_COROUTINES.md` e
`loading_fade_contract.json` também não estão presentes localmente e não
foram usados; `AVATAR_WORLD_MASTER_PLAN.md` está presente em `inputs/`
mas **não foi consultado nem usado** — nada acrescenta a um slot sem bytes.

## A alternativa genérica e por que não substitui o slot

O único alvo registrado (`0x287aa20`) é um **registro estático** de um
MethodSpec do mesmo MethodDef 28842, com uma class instantiation (62) e
dados brutos de `Il2CppType` (type code `0x1c`, data `0x1a36`) sem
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
  dado `WaitForObjects<T>`, nem que há generic sharing correto.

Por isso o aceite documentado deste filho é só **documentação do slot +
alternativa**, e o `result.json` deixa explícito que a alternativa não
substitui o slot nem certifica generic sharing. Usá-la como contrato de
lifecycle seria fabricar semântica onde não há bytes de MoveNext.

## A exclusão de escopo registrada

A fila registra para este filho a disposição
`excluded_reimplementation_scope_only` com o motivo "Existing explicit
QA/automation/lobby exclusion; retain inventory and review dependencies",
e o inventário concorda (`scope_disposition:
excluded_reimplementation_scope_only`). Este registro **revê a exclusão
como registrada**, mas **não prova que ela não esconde nenhuma
dependência exigida** — essa prova é impossível com 0 bytes de MoveNext
(ver U6). A exclusão está documentada, não verificada, e nenhum contrato
semântico de lifecycle foi fabricado a partir dela.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U8)

- **U1** — corpo e endereço de MoveNext (ponteiro direto nulo; 0 bytes).
  Resolve com: índice de metadados/codegen (`metadata_methods.jsonl` +
  `libil2cpp.so` + `global-metadata.dat`, só no PC/Drive do usuário).
- **U2** — qual instantiation genérica (se alguma) é a seleção em runtime;
  dados de tipo são `Il2CppType` brutos sem mapeamento provado para TypeDef.
  Resolve com: mapeamento MethodSpec/genérico/nativo + observação em runtime.
- **U3** — todo o comportamento de lifecycle: entrada, estados, yields,
  término, erro, cancelamento, Dispose, Current, Reset, efeitos. Nada sobre
  o que é aguardado, quando o callback `onComplete` (`Action<T[]>`) dispara,
  o que `<safeTimer>5__2` mede, ou se `SAFE_TIMER_LIMIT = 1` limita alguma
  coisa, foi medido — são só nomes.
- **U4** — entrada/factory/ctor: `WaitForObjects()` tem o atributo
  `[IteratorStateMachine]`, mas o corpo é vazio, não há bytes de
  factory/ctor/wrapper e não há `StartCoroutine` no arquivo; a função de
  início sozinha não certificaria a coroutine mesmo se medida.
- **U5** — layout de campos: todos os offsets no `.cs` são `0x0`
  (não recuperados); papéis de `onComplete` e `<safeTimer>5__2` não
  medidos. Resolve com: tabela de campos de metadados (TypeDef 5069).
- **U6 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (ambos blockers do aceite do pai, "Parent prerequisite not
  accepted"); T022/T023 não examinados nesta rodada. A certificação final
  depende deles; o trabalho delimitado **não** esperou a conclusão deles.
  A revisão da exclusão também fica incompleta: documenta a exclusão
  registrada, não prova que ela não esconde dependência exigida.
- **U7** — fronteira QA/autoplay: esta máquina é um enumerador
  `IEnumerator<Object>` gerado pelo compilador; o dono está no namespace
  `PWC.QA.Autoplay` (ferramenta de autoplay de QA), mas isso é só uma
  observação de nome, não evidência de runtime; não há evidência de que
  algo no jogo execute esta máquina, em que timing, ou o que acontece em
  parada/destruição do host. Nenhuma afirmação de que seja uma coroutine
  Unity em execução foi feita.
- **U8** — cobertura global: este registro cobre exatamente 1 das 449
  máquinas; nada afirma sobre os outros 448 filhos, os 458 eventos ou os
  1147 candidatos a closure.

## O que falta para resolver o slot

1. Índice de metadados/codegen que mapeie MethodDef 28842 (token
   `0x060070ab`, rid 28843, slot 6) para um endereço nativo — exige
   `metadata_methods.jsonl`, `global-metadata.dat` e `libil2cpp.so`,
   hoje 404 no main, só no PC/Drive do usuário.
2. Com o endereço recuperado: desassembly de faixa estreita do corpo de
   MoveNext e das janelas irmãs (ctor, Dispose, ambos os Current, Reset)
   para construir a tabela de transições que o aceite do pai exige.
3. Para a questão genérica: o mapeamento MethodSpec/genérico/nativo que
   prove se o alvo registrado (`0x287aa20`) é a seleção em runtime para
   uma instanciação concreta de `WaitForObjects<T>`, e se há generic
   sharing — o registro estático sozinho não prova isso.
4. Revisão independente deste registro, e depois do futuro contrato
   completo, antes que o filho possa ser marcado como done.

## Divergências encontradas

**Nenhuma.** Todos os cruzamentos bateram: censo do slot == entrada do
censo global (status, 0 bytes, 0 instruções, SHA); fila == especificação
proposta (id, dono, máquina, token, dependências, aceite); identidade do
registro 4 de `t026_generic_machines.json` == identidade do método do
censo (def idx 28842, token `0x060070ab`, type idx 5069);
`.cs` do dono == dono/máquina do censo e da fila; inventário == fila
(disposição `excluded_reimplementation_scope_only`, typedef 5069).
Duas ressalvas de leitura do Cpp2IL foram registradas como caveats (não
como divergências): a classe aparece como `<WaitForObjects>d__6` sem o
sufixo de aridade `` `1 `` na declaração (linha 347) mas o ctor mostra
`<WaitForObjects>d__6`1` (linha 367), e todos os offsets de campo são
`0x0` (não recuperados) — enquanto a máquina vizinha
`<WaitForGameObject>d__7` no mesmo arquivo mostra offsets recuperados
(0x10/0x18/0x20/0x28). Uma ressalva de fonte: o
`inputs/t026_acceptance.json` traz `queue_revision: 60` (snapshot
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
- A revisão da exclusão de escopo é só documental: a exclusão
  QA/automation/lobby está registrada na fila e no inventário, mas a prova
  de que ela não esconde dependência exigida **não** foi feita e depende
  dos bytes de MoveNext (U1/U6).
