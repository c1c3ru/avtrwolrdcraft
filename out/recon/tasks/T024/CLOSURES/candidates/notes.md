# T024/CLOSURES/candidates — Onda B

## Resultado

- **Veredito proposto: `accept-partial`.**
- **1.147 candidatos** (censo recontado; ordem e `type_definition_index`
  idênticos ao censo e à Onda A).
- **Captures resolvidos nos 1.147** (eram `unknown` em todos): **2.755 campos**
  parseados da tabela de fields, com o **tipo resolvido em 2.755/2.755**;
  todos os 1.147 candidatos têm ≥1 campo (0 sem campos). `captures` agora é
  estruturado (lista de campos com nome, tipo e token).
- **Feeders: 79 → 1.100 com feeder.** Arestas novas por referência estática
  (`.got` + uso classificado): **6.906**; arestas de `BL` direto da Onda A
  preservadas: 123; **total 7.029**. Sem feeder: **47** (os 39 field-only +
  os 8 não-reais).
- **Os 39 field-only permanecem `unknown`** (0 resolvidos pela regra): têm
  campos (1–9 cada), mas **nenhuma referência decodificável em código**
  (0 cargas `.got`, 0 entradas de uso tag 1/2/3/4/6). Ver § Os 39 field-only.
- **Os 8 não-reais permanecem `false`** (generic sharing, sem corpo nativo);
  também têm campos (1–3 cada) e 0 referências decodificáveis.

## Método

### (a) Captures — tabela de fields

A tabela de fields de `global-metadata.dat` foi localizada **por tiling, não
por rótulo**: o único par de header cuja região tem tamanho igual a 12 × soma
dos `field_count` das TypeDefinitions (87.759 entradas × 12 B) e cujos tokens
têm byte alto `0x04`. É o **par 11** (offset 11.131.224).

**Achado para o coordenador:** o rótulo de `t024_common.py` está errado — o
par 10, que ele chama de `fields`, é a tabela de **parameters** (120.178
entradas × 12 B, tokens `0x08` ParamDef; provado: soma dos
`parameter_count` dos métodos = 120.178). Os rótulos dos pares 9–12 estão
deslocados de um (há um par sem nome no índice 9, 66.216 B, não identificado).
As tabelas que importam para a Onda A (methods/types/images) foram validadas
por tiling e não são afetadas. `find_fields_table()` em
`work/shared/t024b_common.py` localiza a tabela mecanicamente (tiling +
cheque de token) e não fixa o par.

Cada campo foi resolvido pelo índice no array runtime `types` (`0x410CB80`,
46.980 ponteiros): nome completo do tipo (incl. genéricos via
`Il2CppGenericClass` e arrays). Ex.: tdi 69 (`TiledEdgeRenderer
<>c__DisplayClass38_0`, 9 campos): `paths:
System.Collections.Generic.List`1<UnityEngine.Vector2[]>`,
`extraDataListEntries:
System.Collections.Generic.List`1<Game.Level.ExtraDataListEntry>`,
`isCollider: BOOLEAN`, `<>4__this: TiledEdgeRenderer`, `isFloat: BOOLEAN`.
Offsets de campo em runtime (`MetadataRegistration.fieldOffsets`) ficam
**pending** (ver § Resíduos).

### (b) Feeders — varredura `.got` + usos classificados

1. **Conjunto interessante** (`scripts/got_scan.py`): todas as 66.841 entradas
   de uso decodificadas; **2.802 interessantes** — 1.100 de tipo de closure
   (tag 1/2) e 1.702 de método de closure (tag 3); **0** de campo (tag 4) e
   **0** de methodSpec (tag 6) de closure. Contagens de tags conferem
   exatamente com o doc RECON (tag 1: 6.946; tag 3: 14.344; tag 4: 646;
   tag 5: 22.094; tag 6: 16.417; tag 7: 4; bloco não-token: 6.389 — o doc
   registra 6.390; a medição pelo intervalo `0x42e55f8..0x42f1da0` dá 6.389).
2. **Varredura `.got`** (`.text` + `il2cpp`, Capstone com skipdata, chunks de
   1 MB, operandos por regex de `op_str` — sem `detail`, que estoura a
   memória do VM com o buffer de 37 MB): **6.427 cargas** de slots
   interessantes em **1.478 funções** (2.975 de tipo, 3.452 de método).
   Os 1.100 tdis referenciados são exatamente os 1.100 reais; os 47 restantes
   (39 + 8) não são referenciados por nenhuma carga decodificável.
3. **Usos classificados** (`scripts/run_closures_b.py`,
   `work/shared/analyzer.py` — interpretação abstrata com dominância, só
   conta o uso se a proveniência dominar o site): **6.906 eventos** em
   1.478 funções:
   - `allocation` (1.098): o klass do closure chega a `il2cpp_codegen_object_new`
     (`0x1b88970`) — instanciação provada;
   - `instance_use` (2.250): a instância do closure é passada como argumento
     (tipicamente `this` ao `.ctor`);
   - `static_klass_reference` (1.937): o tipo/klass é passado ou armazenado;
   - `method_reference` (1.621): o método do closure é passado como valor
     (caminho de criação de delegate — `ldftn` equivalente; ex. verificado:
     `TrackEntryDelegate..ctor` recebendo o método em `x2`).

Cada aresta nova traz `site`, `function_start`, `kind`, `use_kind`,
`register`, `callee` e `path`; as arestas de `BL` da Onda A estão em
`feeders_static_bl` (preservadas) e as novas em
`feeders_static_reference`.

## Os 39 field-only

Regra aplicada (decidida na Onda B): `real_closure = true` somente com
**campos ≥ 1 E ≥ 1 referência de código à classe**. Os 39 cumprem a primeira
parte (1–9 campos, tipos resolvidos) e falham na segunda: **0 cargas `.got`
e 0 entradas de uso** (tag 1/2/3/4/6) para esses tdis em todo o binário.
Permanecem `unknown` com o motivo exato por registro
(`no code reference to the class (no tag-1 usage load)`).

Isso **não** prova ausência de uso em runtime: a referência pode existir
somente via **bloco não-token** (cujas entradas não são atribuíveis a um
tdi), via **RGCTX** (contexto genérico de execução) ou via **reflexão** —
nenhum desses caminhos deixa entrada de uso decodificável. O que está
provado é a ausência de referência estática decodificável, não a ausência
de instanciação. O filho `DELEGATES/indirect-call-census` (outro
trabalhador) é o caminho para os casos por delegate indireto.

## Resíduos que permanecem (quantificados)

- **47 sem feeder** (4,1%): 39 field-only + 8 não-reais — motivo exato por
  registro em `closures_resolved.jsonl` (`residual_reasons` em
  `result.json`: `field_only_no_code_reference`: 39; `no_feeder_no_got_load`: 47).
- **39 field-only `unknown`**: ver § Os 39 field-only.
- **8 não-reais `false`**: sem corpo nativo próprio (generic sharing); a
  reavaliação por campos não os reverte — os campos existem (1–3), mas não há
  método com `vaddr` nem referência de código. Se a instanciação compartilhada
  em runtime for considerada "real closure", é decisão de definição, não de
  evidência nova.
- **Offsets de campo em runtime: pending** nos 1.147. Motivo: o script de
  referência do T021 (`il2cpp_field_offsets.py`) não está disponível
  localmente e a busca pelo padrão `qword N | ptr | qword N` em `.data.rel.ro`
  não foi executada nesta onda.
- **199 de 1.478 funções têm blocos inalcançáveis no CFG** (alvos de
  `br`/jump-table, cujos sucessores são desconhecidos): os usos nesses blocos
  não são reivindicados — direção conservadora. O caso sistemático (bloco de
  entrada terminando em `b` para trampolim compartilhado fora da função) foi
  corrigido (ver § Correções no analisador).
- **Arestas de exceção (LSDA) não modeladas** e **chamadas não-retornantes
  não modeladas**: limitação conhecida do analisador.

## Correções no analisador durante a Onda B

- **Trampolins compartilhados:** funções cujo bloco de entrada termina em `b`
  para um stub fora da função (`ldr rd, [rn, #off]` + `b #ret` de volta para
  dentro) tinham todos os blocos seguintes marcados como inalcançáveis, e
  nenhum uso era provado por dominância. O analisador agora reconhece o stub
  (2 instruções, retorno para dentro de `[start, end)`), adiciona a aresta de
  CFG e aplica a carga do stub ao registrador. Verificado na função
  `0x21d0fe0` (tdi 4859): blocos alcançáveis 1 → 21 de 23; `allocation` e
  `instance_use` passam a `path_ok`. Sem a correção, esse candidato ficava
  sem feeder.
- **`cbz`/`cbnz`/`tbz`/`tbnz`/`b.cond`** não modificam registradores (antes,
  `cbz x0, …` marcava `x0` como desconhecido).
- **Serialização dos argumentos:** bug de índice duplo truncava cada argumento
  a 1 caractere; corrigido — `call_args` traz os valores completos.
- **Valores `object` agora carregam o dict `klass`** (com
  `type_definition_index`), para que a instância seja ligada ao closure.
- **Tail calls (`b` para método conhecido)** registradas como chamadas.
- **`Invoke`/`GetValue` com identidade nula** não são mais `resolved`.

## Verificação

- **Contagens:** 1.147 linhas em `closures_resolved.jsonl`; ordem e tdi
  idênticos ao censo e à Onda A; `captures` estruturado nos 1.147;
  `feeders_static_bl` soma 123 (igual à Onda A); arestas novas somam 6.906.
- **Verificação à mão (desassembly lido diretamente):**
  - `allocation` do `<>c__DisplayClass1_0` (tdi 14, site `0x1c55658`):
    `ldr x0, [x22]; bl 0x1b88970` — `new <>c__DisplayClass1_0()`.
  - `method_reference` do mesmo candidato (site `0x1c556ec`): `x2` = método
    tag 3 mdi 46 (`<OnTargetExit>b__0`, slot `0x41acd00` → uso `0x43379f0`),
    `x1` = instância do closure, alvo `0x34d8bd8` =
    `spine-csharp.dll|TrackEntryDelegate..ctor` — criação de delegate
    genuína. O tipo vem do slot `0x41accf8` → tag 1, índice 34973.
  - tdi 530 (`PazuCore.Purchaser <>c__DisplayClass47_0`): 6 cargas `.got`
    (tipo + método) na função `0x1ca4c20`; os usos existem mas 2 têm
    `path_ok False` (definição em bloco que não domina o site) e 2 têm
    `path_ok True` como `instance_use` (objeto passado ao `.ctor`) — após a
    correção do valor `object`, o candidato ganha feeder.
  - tdi 4859 (último sem feeder antes da correção do trampolim): ver
    § Correções no analisador.
- **Verificação cruzada (REFLECTION):** a re-decodificação direta das
  entradas de uso dos 6.023 handles de `GetTypeFromHandle` confirma que
  **todos** são do bloco não-token (0 tag 1/2) — ver
  `got_scan_summary.json` (`reflection_crosscheck`) e as notas do filho
  REFLECTION.
- **SHAs dos insumos** verificados antes de cada geração
  (`verify_inputs()`): `libil2cpp.so` `b63661fa…`,
  `global-metadata.dat` `1ea14cf5…`, `metadata_methods.jsonl` `7d6a73ce…`,
  censo `closure_candidates.jsonl` `5e9a5520…`.

## Arquivos

- `closures_resolved.jsonl` — 1.147 linhas; registro da Onda A + `captures`
  estruturado, `feeders_static_bl`, `feeders_static_reference`, `feeders`
  (união), `got_loads`, `got_load_functions`.
- `got_loads.jsonl` — 6.427 cargas `.got` interessantes.
- `interesting_usage.jsonl` / `interesting_slots.jsonl` — 2.802 entradas/slots.
- `got_scan_summary.json` — contagens da varredura e da verificação cruzada.
- `result.json` — contagens e resíduos.
- `scripts/got_scan.py`, `scripts/run_closures_b.py` — geradores
  (reproduzíveis; ~60 s + ~15 s).
- Analisador e módulos comuns em `../shared/` (`analyzer.py`, `t024b_common.py`).

## Estado proposto

`accept-partial` — captures resolvidos nos 1.147 e feeders estendidos de 79
para 1.100 candidatos por referência estática, com 6.906 arestas novas
classificadas e verificadas por amostra. Restam 47 sem feeder (39 field-only
`unknown` por ausência de referência decodificável, 8 não-reais `false` por
generic sharing) e os offsets de campo como pending. Nenhum veredito forçado;
nada inventado.
