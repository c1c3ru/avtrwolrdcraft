# T024/REFLECTION/call-sites — Onda B

## Resultado

- **Veredito proposto: `accept-partial`.**
- **11.078 call sites** (censo da Onda A copiado verbatim; 11.078/11.078 sites e APIs idênticos ao censo).
- **Alvo refletido resolvido: 1; parcial: 139; desconhecido: 10.938.**
- O único `resolved` é `System.Reflection.Assembly.Load` no site `0x31fd078`,
  nome do assembly `I18N, Version=4.0.0.0, Culture=neutral,
  PublicKeyToken=0738eb9f132ed756` — verificado à mão (ver § Verificação).
- `System.Type.GetTypeFromHandle` (10.602 sites, 95,7% do total): **0 resolvidos**.
  É o resíduo dominante e a causa é estrutural, não falta de análise (ver § Por que
  GetTypeFromHandle não resolve).

## Método

Interpretação abstrata para frente, por função, com dominância de definições
(`work/shared/analyzer.py`, `FunctionAnalyzer`), sobre o desassembly Capstone de
`libil2cpp.so` (SHA `b63661fa…`). Cada função que contém call sites foi analisada
uma vez: **3.803 funções**, todas com `coverage_ok` (nenhuma parou em instrução
inválida; nenhum intervalo de função ausente). Em cada `bl`/`blr` para uma API de
reflexão (lista fechada das 91 APIs da Onda A), o alvo é resolvido a partir dos
argumentos correntes em `x0`–`x7`:

- handle de tipo (`GetTypeFromHandle`): entrada de uso do slot `.got` carregado
  (`adrp`+`ldr` → `ldr [slot]`), decodificada pela tabela de uso
  (`work/shared/t024b_common.py`, `UsageTable` + `make_usage_resolver`):
  tag 1/2 = índice no array runtime `types`; tag 3 = método; tag 4 = campo;
  tag 5 = literal de string (layout `(comprimento, offset)` provado por tiling);
  tag 6 = methodSpec; tag 7 = não decodificado;
- nome de membro (`GetMethod`/`GetProperty`/`GetField` e afins): literal de string
  (tag 5) ou resultado de `System.String.Concat`;
- encadeamento: o resultado de uma chamada de reflexão anterior na mesma função
  (`GetTypeFromHandle` → `GetMethod` → `MethodBase.Invoke`) é propagado como valor
  (`type`/`method`/`field`/`property`); `System.Object.GetType` é tratado como
  produtor (`runtime_type_of_object`), não como site do censo;
- um valor só conta como válido no site se **todas** as suas ligações de proveniência
  dominarem o bloco do site (CFG por blocos básicos + dominadores); funções com
  `br` (salto indireto) têm as resoluções rebaixadas para `partial`
  (neste run, o rebaixamento não alterou nenhuma contagem: os 2.172 sites em
  funções com `br` já eram `unknown`/`partial` por outros motivos).

Regras de status: `resolved` só com identidade completa e caminho reto
(nome **e** tipo, no caso de membro; tipo concreto, no caso de `GetTypeFromHandle`);
`partial` quando parte da identidade é conhecida (ex.: nome do método conhecido,
tipo declarador desconhecido); `unknown` com o motivo exato
(`non_token_block_6390`, `field_load:…`, `load_from_unk`, `call_result:0x…`,
`function_parameter`, etc.). Nenhum valor é reportado a partir de um caminho que
não alcança o site.

Detalhes de implementação relevantes, encontrados e corrigidos durante a Onda B:

- **Tail calls:** 158 sites do censo são `b` (salto incondicional) para a API e não
  `bl` — o epílogo da função restaura registradores e faz tail-call. O analisador
  passou a registrá-los como chamadas (`tail_call: true` no registro). Sem isso,
  158 sites ficavam como `site_not_decoded_in_function_analysis`; agora são 0.
- **`cbz`/`cbnz`/`tbz`/`tbnz`/`b.cond`** não modificam registradores (antes,
  `cbz x0, …` marcava `x0` como desconhecido e quebrava cadeias).
- **Serialização dos argumentos:** um bug de índice duplo (`_val_json(a[0])`
  onde `a` já era o valor) truncava cada argumento a 1 caractere
  (`{"kind": "r", "value": "es"}`); corrigido — `call_args` agora traz os valores
  completos.
- **`Invoke` com método nulo:** `MethodBase.Invoke`/`ConstructorInfo.Invoke` com
  o método encadeado desconhecido eram reportados como `resolved` com
  `method: null`; agora são `unknown` (ou `partial` quando só o nome é conhecido).
  O mesmo para `GetValue`/`SetValue` sem tipo declarador (`resolved` → `partial`).

## Por que GetTypeFromHandle não resolve (0/10.602)

Famílias de motivo, para os 10.602 sites de `GetTypeFromHandle`:

| motivo | n | % |
|---|---|---|
| `non_token_block_6390` (handle em entrada de uso do bloco não-token) | 6.031 | 56,9 |
| cadeia de campo / RGCTX (`field_load:…`, ex. `obj→0xc0→0x18`) | 3.142 | 29,6 |
| `load_from_unk` (base do objeto perdida no rastreio) | 1.318 | 12,4 |
| resultado de chamada encadeado (`call_result:…`, incl. `GetTypeFromHandle` interno) | 106 | 1,0 |
| outros (`addr_load`, `load_from_const`) | 5 | 0,0 |

- **Bloco não-token (6.031):** o handle vem de uma entrada de uso em
  `0x42e55f8..0x42f1da0` (6.389 entradas de 64 bits que não seguem a regra de
  token — o doc RECON registra 6.390; a medição pelo intervalo dá 6.389). É o caso do `typeof(X)`
  de tipos próprios do jogo (ex.: `LeanTest.expect`, site `0x1c7303c`, e os 160
  sites do `.cctor` de `LevelCharacterSkinsCAData`). O valor só existe depois de
  `InitializeRuntimeMetadata` em tempo de execução; estaticamente não há como
  decodificá-lo — tentativas de XOR/soma/rotação já falharam (doc citado). Não é
  limitação do analisador: **nenhum** site de `GetTypeFromHandle` com handle direto
  de slot `.got` apontou para uma entrada tag 1/2 (ver § Verificação cruzada).
- **Cadeia de campo / RGCTX (3.142):** o handle é lido de um campo de um objeto em
  tempo de execução — o padrão de `typeof(T)` dentro de método genérico, onde `T`
  vem do contexto genérico de execução (RGCTX). Ex. verificado à mão, site
  `0x25b42b4` (`Game.Level.LevelValueProvider.GetValue`): `x25 = obj→0xc0→0x18`,
  com `0x1b7b940` retornando a estrutura de contexto. Genuinamente orientado a
  dados; o `unknown` está correto.
- **`load_from_unk` (1.318):** a base do objeto perdeu a proveniência no rastreio
  (ex. verificado à mão, site `0x24e7948`: handle em `x20→0x38→0x38`, com `x20`
  perdido). Mesmo com rastreio perfeito, esses casos virariam cadeia de campo
  (`unknown`, orientado a dados) — não mudariam a contagem de resolvidos. É uma
  limitação do analisador, registrada como seguimento, não como resíduo de alvo.
- **Encadeado (106):** o handle é o resultado de outro `GetTypeFromHandle`
  desconhecido (bloco) ou de outra chamada; herda o `unknown`.

## Parcial (139) e o único resolvido

| API | partial | detalhe |
|---|---|---|
| `System.Type.GetMethod` | 95 | nome conhecido, tipo declarador desconhecido (67 via `GetTypeFromHandle` em bloco; 15 via chamada indireta; resto: parâmetro/campo) |
| `System.Type.GetProperty` | 24 | idem |
| `System.Type.GetField` | 13 | idem |
| `System.Reflection.MethodBase.Invoke` | 6 | nome do método conhecido (`type_unknown`) |
| `System.Reflection.PropertyInfo.GetValue` | 1 | propriedade `Instance`, tipo declarador desconhecido |

O único `resolved` (`Assembly.Load`, site `0x31fd078`) tem o nome completo do
assembly como identidade — não depende de tipo.

## Resíduos que permanecem (quantificados)

- **10.938 `unknown`** (98,7%): motivo exato por site em
  `reflection_call_sites.jsonl` (`target_unknown_reason`); famílias acima.
  O resíduo dominante é o bloco não-token (6.031) — só se resolve com a
  decodificação das 6.389 entradas do bloco (trabalho de RE, fora do escopo
  desta onda) ou com execução do jogo.
- **19 APIs com `vaddr` nulo** (listadas em `result.json`,
  `reflection_apis_null_vaddr`): sem sites `bl` por construção; lacuna de
  detecção inalterada desde a Onda A.
- **`load_from_unk` (1.335 no total, motivo exato):** melhorar o rastreio de bases (prólogo,
  `ldp` com base não-`sp`, `mov` entre chamadas) reduziria este motivo, mas não
  aumentaria resolvidos — os valores subjacentes são campos de objetos em tempo
  de execução.
- **Arestas de exceção (LSDA) não modeladas** e **chamadas não-retornantes não
  modeladas**: limitação conhecida do analisador; nenhum site foi afetado de
  forma identificável neste run (todas as 3.803 funções com `coverage_ok`).

## Verificação

- **Contagens:** 11.078 linhas em `reflection_call_sites.jsonl`; 11.078/11.078
  sites e APIs idênticos ao censo da Onda A (comparação campo a campo
  `site`+`api`); `reflection_apis.jsonl` byte-idêntico ao da Onda A.
- **Funções:** 3.803 com sites; 0 sem intervalo de função; 0 sites não
  decodificados (eram 158 antes do suporte a tail call).
- **Verificação à mão (desassembly lido diretamente):**
  - `Assembly.Load` `0x31fd078`: alvo `0x3296aa0` = `mscorlib.dll|
    System.Reflection.Assembly.Load` (mdi 45564, 1 parâmetro); slot `.got`
    `0x41e3578` → uso `0x434ae48`, tag 5, índice 7233 → literal
    `I18N, Version=4.0.0.0, Culture=neutral, PublicKeyToken=0738eb9f132ed756`.
  - `GetTypeFromHandle` `0x1c7303c` (`LeanTest.expect`): handle da entrada de
    uso do bloco não-token — `unknown` correto.
  - `.cctor` de `LevelCharacterSkinsCAData` (160 sites): handles do bloco
    não-token (ex.: slot `0x41d58d0` → uso `0x42e67c0`, dentro do bloco).
  - `GetMethod` em `LevelValueProvider.GetValue` (sites `0x1e0b274`,
    `0x1e0b338`, `0x1e0b3fc`): tipo de `System.Object.GetType` aplicado a campo
    e nome de campo/`String.Concat` — orientado a dados, `unknown` com
    proveniência exata.
  - `0x25b42b4` (cadeia RGCTX) e `0x24e7948` (cadeia de campo com base perdida):
    `unknown` correto, conforme § Por que GetTypeFromHandle não resolve.
- **Verificação cruzada (independente do analisador):** a re-decodificação
  direta das entradas de uso dos 6.031 handles de `GetTypeFromHandle`
  (`UsageTable.decode`, sem passar pelo resolvedor) confirma que **todos**
  são do bloco não-token (0 tag 1/2) — ver `got_scan_summary.json`
  (`reflection_crosscheck`) no filho CLOSURES.
- **6.023 é a contagem do crosscheck do filho CLOSURES**
  (`got_scan_summary.json`: `gtfh_sites_with_direct_slot_handle` = 6023 — só
  handles diretos de slot), não a contagem final de motivos (6.031).
- **SHAs dos insumos** verificados antes da geração (`verify_inputs()`):
  `libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
  `metadata_methods.jsonl` `7d6a73ce…`.

## Arquivos

- `reflection_call_sites.jsonl` — 11.078 linhas; censo da Onda A + campos
  `target`, `target_status`, `target_unknown_reason`, `target_path`,
  `call_args`, `tail_call` (quando aplicável), `function_has_indirect_branch`.
- `reflection_apis.jsonl` — cópia verbatim da Onda A (91 APIs).
- `result.json` — contagens por API e por motivo, lista das 19 APIs sem `vaddr`.
- `scripts/run_reflection_b.py` — gerador (reproduzível; ~50 s).
- Analisador e módulos comuns em `../shared/` (`analyzer.py`, `t024b_common.py`).

## Estado proposto

`accept-partial` — a análise de strings/argumentos foi feita por item nos 11.078
sites, com 1 resolvido, 139 parciais e 10.938 desconhecidos com motivo exato. O
resíduo dominante (bloco não-token, 6.031 sites) é estrutural: o handle só existe
em tempo de execução. Nenhum alvo foi forçado; nada foi inventado.
