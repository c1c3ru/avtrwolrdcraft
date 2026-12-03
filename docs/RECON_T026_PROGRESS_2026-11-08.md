# T026 — universo corrigido, censo de fluxo e fronteira do scheduler

**T026 continua aberta.** O aceite não é satisfeito pela existência de assembly, grafos locais ou tabelas parciais. A fila contém 449 filhos por identidade de máquina: o next-frame anterior está `ready`; os 448 novos continuam `pending`, sujeitos às dependências T022–T025. O pai depende de T024/T025. O auditor [t026_acceptance.json](../reports/recon/t026_acceptance.json) registra o snapshot e os bloqueios sem alterar a fila.

## Universo recuperado

A enumeração por interfaces originais substitui a classificação antiga por nomes:

| Conjunto | Total |
| --- | ---: |
| Tipos com interfaces reconhecidas | 449 |
| Enumeradores | 387 |
| IAsyncStateMachine | 62 |
| Entradas históricas reconciliadas | 437: 380 enumeradores e 57 async |
| Entradas adicionais detectadas | 12 |
| Declarações de eventos | 458 |
| Candidatas a closure por forma de nome | 1.147 |

O agrupamento histórico de 169 inclui 138 gameplay e 31 mundo/home/loja. Há mais 38 candidatos Game/PWC e o helper next-frame concreto já exigido; 115 dependências condicionais, 34 escopos não resolvidos e 92 exclusões QA/lobby continuam explícitos. As exclusões são de reimplementação, sem ocultar dependências necessárias. Interfaces herdadas, máquinas manuais e callbacks fora dessas formas ainda exigem descoberta; não foi declarado um universo global completo.

O gerador inicialmente omitia campos de histórico vazios exigidos pelo importador da fila. A primeira importação foi recusada antes de qualquer escrita. Corrigido o produtor e acrescentado teste com o **importador real em fila temporária**. Um coordenador concorrente importou as 448 especificações finais na revisão 50; esta frente conferiu igualdade de IDs, dependências, escopos, inputs e outputs e preservou o filho existente. Não houve duplicação nem promoção de estado.

Fontes: [produtor](../tools/recon_t026_inventory.py), [relatório](../reports/recon/t026_inventory.json), [revisão independente](../reports/recon/t026_inventory_review.json), [manifesto](../reports/recon/t026_machine_children_2026-11-08.json) e [reconciliação da fila](../reports/recon/t026_queue_reconciliation.json).

## Censo de MoveNext

Foram preservadas janelas originais para 445 métodos, totalizando **411.168 bytes** e **86.204 instruções alcançáveis** sob hipóteses declaradas. Nenhuma janela atingiu o cap de 64 KiB. Cada entrada tem bytes, hash, identidade metadata/codegen e grafo local com chamadas e saídas.

O decoder conserva alvos indiretos desconhecidos, admite retorno normal de chamadas apenas para explorar o grafo e interrompe encodings de controle não modelados. Não extrai daí semântica de estado, efeitos de campos, exceções ou tempo. O início metadata seguinte é limite operacional, não prova do corpo inteiro.

O produtor valida também o tipo proprietário, MethodDef, token, aridade e ponteiro original, inclusive ponteiro nulo; um input adulterado não pode omitir código ao fingir um slot nulo. A revisão independente conferiu as 449 identidades e todos os bytes/grafos do lote.

Fontes: [produtor](../tools/recon_t026_flow_census.py), [relatório](../reports/recon/t026_flow_census.json) e [revisão](../reports/recon/t026_flow_census_review.json). Arquivos volumosos: `out/recon/t026-flow-census/`.

## Quatro slots nulos e alternativas genéricas

Os slots diretos nulos foram preservados:

| Dono/máquina | MethodDef | Alternativas registradas |
| --- | ---: | ---: |
| Poly2Tri.FixedArray3 / Enumerate | 2009 | 3 |
| SimpleUI.Scheduler / ForEachTask | 2936 | 1 |
| SimpleUI.Scheduler / ForEachTaskNonLinear | 2942 | 1 |
| QAAutoPlayUtils / WaitForObjects | 28842 | 1 |

MethodSpecs e a tabela de funções genéricas fornecem seis alvos compilados distintos, com bytes e grafos locais próprios. Essas alternativas **não substituem os slots nulos**, não escolhem uma instanciação em runtime e não certificam generic sharing ou contratos completos. Os argumentos Il2CppType ficam brutos quando não há interpretação geral segura do union `data`.

Fontes: [produtor](../tools/recon_t026_generic_machines.py) e [relatório](../reports/recon/t026_generic_machines.json); bytes/grafos em `out/recon/t026-generic-machines/`.

## Helper com condição e timeout

Oito métodos de `ExecuteOnConditionCoroutine` e nove campos foram vinculados por metadata, codegen e fieldOffsets, incluindo tipos de Action/Func<Boolean>/WaitForSeconds.

| Estado/caminho | Regra estática sustentada |
| --- | --- |
| Entrada 0 | state=-1; intervalo ordenado abaixo do float32 0,1 é limitado e gera log; cria um WaitForSeconds; acumulador=0; avalia condição antes de qualquer yield |
| Condição falsa | Current recebe o wait já criado; state=1; retorna true |
| Retomada 1 | state=-1; acumulador soma checkInterval; verifica timeout **antes** de consultar de novo a condição |
| Timeout habilitado e alcançado | Callback opcional de timeout, depois retorna false |
| Condição verdadeira | Action obrigatório; retorna false se ele retornar normalmente |
| Predicado ou Action obrigatório nulo | Caminho ao helper de falha; tipo/propagação de exceção não reconstruídos |
| Dispose | RET sem alteração de estado ou limpeza de referências |
| Current / Reset | Getters leem +0x18; Reset constrói NotSupportedException e segue ao helper de exceção |

O acumulador é soma dos intervalos configurados, não deltaTime ou relógio real. Comparações float preservam o caso unordered: NaN evita clamp/timeout nesses branches. Comportamento de WaitForSeconds para esses valores e efeitos dos callbacks não foram executados.

Fontes: [produtor](../tools/recon_t026_condition.py), [relatório](../reports/recon/t026_condition.json) e [revisão independente](../reports/recon/t026_condition_review.json).

## Fronteira Unity: bytes e referência externa separados

Oito wrappers originais e onze argumentos exatos de resolução de icall foram conferidos. StartCoroutine(IEnumerator), StopCoroutine(IEnumerator) e StopCoroutine(Coroutine) têm guardas de routine e de objeto MonoBehaviour; o caminho de routine nulo constrói **NullReferenceException**, com literal `routine is null`, antes de seguir ao helper de exceção. A assinatura do construtor foi recuperada dos bytes/metadados; não foi presumida como ArgumentNullException.

Os wrappers encaminham host/routine ao ponteiro nativo em cache. StopCoroutine(string) e StopAllCoroutines são trampolins para icall; seus corpos gerenciados inspecionados não comprovam a validação nem o algoritmo do scheduler nativo.

A documentação oficial Unity 2022.3 declara que coroutines podem ser interrompidas por handle/enumerador/nome correspondente e que StopAll atua no comportamento receptor. Isso é contrato publicado de API, não observação do APK. [StopCoroutine](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/MonoBehaviour.StopCoroutine.html), [StopAllCoroutines](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/MonoBehaviour.StopAllCoroutines.html).

Segundo a mesma referência, desativar o GameObject ou destruir o MonoBehaviour interrompe suas coroutines; apenas desabilitar o componente não as interrompe. Não há garantia geral de ordem de conclusão. [StartCoroutine](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/MonoBehaviour.StartCoroutine.html).

WaitForSeconds usa tempo escalado e retomada em frame elegível, sem garantir uma duração exata de relógio. Essa referência não mede os callbacks do original. [WaitForSeconds](https://docs.unity3d.com/2022.3/Documentation/ScriptReference/WaitForSeconds.html).

Fontes do recorte nativo: [produtor](../tools/recon_t026_scheduler.py), [relatório](../reports/recon/t026_scheduler.json), [revisão independente](../reports/recon/t026_scheduler_review.json).

## Verificação e aparelho

As rodadas focadas novas passaram **43 testes**, sem falhas: inventário 8, censo 8, alternativas genéricas 4, condição 15 e scheduler 8. São execuções separadas; não se afirma uma execução única de toda a suíte. As 16 verificações do lote anterior de next-frame/hook estão registradas em [RECON_T026_NEXT_FRAME.md](RECON_T026_NEXT_FRAME.md).

A consulta ADB autorizada encontrou o aparelho e seu launcher em primeiro plano. O pacote instalado declara **1.228 / code229**, enquanto o par analisado pertence à **1.227 / code228**. Nenhum jogo foi iniciado, reinstalado ou teve dados alterados. A versão instalada não fornece aceite de runtime para o binário anterior, e não foi verificado hash do APK instalado. Recibo: [t026_device_version_check.json](../reports/recon/t026_device_version_check.json).

## Bloqueios de conclusão

- T024/T025 do pai e T022–T025 dos 448 novos filhos ainda não possuem aceite completo. `prepare` do filho de LevelButton confirma esses bloqueios; não foram removidos para permitir execução.
- As máquinas obrigatórias ainda precisam de contratos completos de entrada/estados/yields/término/erro/cancelamento, efeitos e revisão. Inventário e grafos não substituem esses contratos.
- Descoberta de interfaces herdadas/manuais e de eventos/callbacks permanece aberta.
- Helpers, regiões de exceção, alvos dinâmicos e scheduler nativo continuam sem recuperação completa.
- A última tentativa Hopper permanece bloqueada por readiness da bridge; não foi repetida sem alteração do bloqueio. A confirmação sobre licença/importação segue pendente.
- Não há referência em execução vinculada por hash à 1.227 no aparelho consultado.

Nenhuma dependência ou critério foi reduzido para encerrar T026. Trabalho de outra frente em T025 foi preservado.

## Reprodução

```bash
python3 tools/recon_t026_inventory.py
python3 tools/recon_t026_flow_census.py
python3 tools/recon_t026_generic_machines.py
python3 tools/recon_t026_condition.py
python3 tools/recon_t026_scheduler.py
python3 tools/recon_t026_acceptance.py
```

Os produtores de descoberta/censo não alteram a fila. Os manifests exigem reconciliação antes de importar; o lote final já está registrado e não deve ser importado novamente.
