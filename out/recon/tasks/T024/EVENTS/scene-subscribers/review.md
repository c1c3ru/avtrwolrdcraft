# Revisão independente — T024/EVENTS/scene-subscribers (Onda B)

**Veredito adjudicado: accept** (trabalhador propôs accept; veredito sustentado).
Revisor independente; arquivos do trabalhador só lidos; nada escrito no GitHub.
Re-derivação própria com implementação nova (`review/check_b.py`, 62 checks,
todos PASS; log em `review/check_b.log`): leitores ELF/metadata, decodificador
de blobs de atributo e resolução por vtable escritos do zero pelo revisor
(não importam os scripts do trabalhador nem `t024_common`/`t024b_common`);
capstone 5.0.7 próprio.

## O que a Onda B tinha de resolver (fix-ups da Onda A)

- **D1** — ordem de invocação do Stage2: decodificar `DefaultExecutionOrder`
  das duas classes, ou estabelecer que nenhuma das duas o carrega — o que
  fecha o item como "sem sinal estático; ordem é Unity-default/runtime-only"
  (a própria revisão da Onda A definiu esse segundo desfecho como aceitável).
- **D2** — handler da remoção em 0x1d6fb00: resolver por disassembly manual e
  atualizar a linha para `confirmed`.

Ambos foram resolvidos como especificado. O resíduo central (a ordem em si)
continua desconhecido — por construção, não por falta de checagem — e segue
documentado como unknown `T024/stage2_invocation_order_runtime_only`. Isso
sustenta **accept**, não accept-partial: o critério de aceitação da Onda A
previa exatamente esse fechamento, e não resta defeito material no escopo
deste filho. Os unknowns herdados (T022/T023, runtime validation) estão fora
do escopo do filho.

## Checks (62/62 PASS — resumo por grupo; detalhe em check_b.log)

| Grupo | Resultado |
|---|---|
| Insumos: SHAs de libil2cpp.so, global-metadata.dat, metadata_methods.jsonl (120.743 linhas) | PASS (iguais a result.json) |
| ELF: LOADs re-derivados; delta do segmento .text = 0x4000; file_offset de 0x1d6fb00 = 0x1d6bb00 | PASS |
| D2 — disassembly de OnDestroy 0x1d6fa58: `ldr x8, [x19]` @0x1d6fac0; `ldr x2, [x8, #0x1b0]` @0x1d6fad0; `bl 0x305a558` @0x1d6fae4; `bl 0x3cdc120` @0x1d6fb00 | PASS |
| D2 — 0x3cdc120 = `SceneManager.remove_activeSceneChanged` (mdi 87583); 0x305a558 = `UnityAction`2[Scene,Scene]..ctor` (spec 65694, filho 2) | PASS |
| D2 — .ctor trata x2 como MethodInfo*: `ldr x8, [x2, #8]`; `str x2, [x0, #0x28]`; `mov x21, x2`; `ldrb w22, [x21, #0x52]`; `cmp w22, #2` | PASS |
| D2 — âncora 0xe0 (`cctor_finished_or_no_cctor`): `ldr w8, [x0, #0xe0]` em OnDestroy 0x1d6fa58 e no .cctor de PWC.GameSceneManager (3 ocorrências) | PASS |
| D2 — vtable typedef 1481: vtable_start 14522, count 9; slot 7 = OnActiveSceneChanged (mdi 8548, raw 0x600042c9, tag 3); slot = (0x1b0−0x138−8)/16 = 7, divisão exata; campos slot 8546→6, 8547→5, 8548→7, 8549→8 batem com a tabela | PASS |
| D2 — assinatura: parameterStart(8548) = 6541 = soma cumulativa dos parameter_count; soma total = 120.178 = entradas da tabela em 9689088; params = (scene1: Scene, scene2: Scene) | PASS |
| D2 — exclusão da leitura alternativa: mdi 8549 tem 0 parâmetros; com VTABLE_OFF=0x130 a carga leria vtable[8].methodPtr (ponteiro de código); só 0x138 lê .method (slot 7) | PASS (ver O1) |
| D2 — 2 das 6 remoções re-derivadas (0x1c94118 FileManager→mdi 3881; 0x20d295c MPManager→mdi 24128): branch B→0x3cdc120 + BL→0x305a558 + GOT→usage→tag 3→mdi, tudo conferindo com o JSONL | PASS |
| D1 — layout: par header pos 200 = blobs (14884804, 777032 B); pos 208 = attributesInfo (15661836, 347544 B = 43.443 × 8 B); pos 216 = 16009380/33396 (fim de attributesInfo, não o início) | PASS |
| D1 — última entrada = padding (0x20000000, 777029) + 3 bytes 0xCC; starts não-decrescentes; soma por imagem = 43.442; tiling contíguo; tokens da imagem 0 ordenados; imagem 0 = Assembly-CSharp.dll | PASS |
| D1 — tokens 0x2001342 e 0x200172c AUSENTES (bisect 1455: vizinhos 0x200133d/0x2001345; bisect 1825: vizinhos 0x2001728/0x200172d), também dentro da faixa da imagem 0 | PASS |
| D1 — typedef 11670 = UnityEngine.DefaultExecutionOrder, token 0x200012b, byval 19370 | PASS |
| D1 — decodificador próprio, validação global: **43.442/43.442 blobs com consumo exato, 0 falhas; 0 métodos não-.ctor; 0 typedefs declarantes que não derivam de System.Attribute** | PASS |
| D1 — controle positivo: DEO ocorre exatamente 3× no metadata inteiro, donos e valores conferidos (+1, −100, +1) | PASS |
| D1 — TYPES_VA 0x410cb80 validado empiricamente (16.841 byval CLASS/VALUETYPE resolvem para si; 18 são os primitivos com código próprio) | PASS |
| JSONL: 26 linhas (5+9+4+6+2); 6/6 remoções activeSceneChanged `confirmed`; contagens de result.json coerentes; unknown D1 removido, runtime_only mantido; exatamente 3 linhas alteradas vs Onda A (21, 25, 26), resto verbatim | PASS |
| Regiões 16009380/16042776: valores compatíveis com índices de tipo (< 46980) e ranges (< 8349) — caracterização das notes sustentada | PASS |

## Defeitos

**R1 (menor, não-bloqueante) — notes.md: localização de attributesInfo
escrita de forma errada/autocontraditória.**
- `notes.md`, seção D1: "`attributesInfo` fica em 16009380 com 347.544 B".
  O valor mecânico correto é **15661836** (par de header pos 208; constante
  `ATTR_OFF` do próprio script, validada por tiling + parse global de
  43.442 blobs). **16009380 é o FIM de attributesInfo**
  (15661836 + 347544) — e a frase seguinte das notes diz corretamente que
  "as regiões em 16009380/16042776 não são attributesInfo/attributeTypes".
  As duas frases se contradizem como escritas.
- O script, o JSON de evidência e o veredito não dependem do número da
  prosa (todos usam 15661836); por isso o defeito não bloqueia o accept.
- **Fix-up:** reescrever a frase como: "`attributesInfo` fica em 15661836,
  347.544 B = 43.443 entradas de 8 B, terminando em 16009380".

## Observações

- **O1 — D2 é sobre-determinado (confirmação adicionada pelo revisor).**
  Além da derivação do trabalhador (header 2022.3 → VTABLE_OFF 0x138 →
  slot 7), o revisor verificou que: (a) o .ctor faz `cmp w22, #2` sobre o
  `parameters_count` lido do MethodInfo, i.e. o delegate exige handler de
  2 parâmetros; (b) a única leitura alternativa com `.method` (slot 8,
  que exigiria VTABLE_OFF=0x128) é `OnCurrencyBalanceChangedPostClaim`
  (mdi 8549), que tem **0 parâmetros**; (c) com VTABLE_OFF=0x130 ou 0x140
  a carga leria um `methodPtr` (ponteiro de código), não um MethodInfo*.
  O handler slot 7 é, portanto, a única leitura compatível com o uso de
  x2 — mesmo sem confiar no header. O argumento de exclusão do
  trabalhador está correto (re-derivado: (0x1b0−0x130−8)/16 = 7,5, não 8).
- **O2 — rótulos parameters/fields do cabeçalho: deslocamento, não troca
  simples.** A soma total de `parameter_count` é 120.178 = entradas da
  tabela em 9689088 (a região rotulada `fields`), e a soma total de
  `field_count` é 87.759 = 1053108 B = região em 11131224 (rotulada
  `genericParameters`). Ou seja, os rótulos estão deslocados a partir de
  ~pos 80; a conclusão operacional do trabalhador (tabela de parameters
  em 9689088; `parameterStart` = u32 no offset 16 da MethodDefinition,
  confirmado pela soma cumulativa 6541) está empiricamente correta e a
  assinatura do D2 independe dos rótulos. Impacto zero neste filho:
  nenhum artefato depende de nomes de campos (`load_fields` lê a tabela
  de parameters como fields, mas só para nomear membros nomeados, e
  nenhum nome de campo é registrado nos artefatos).
- **O3 — precisão sobre o `.cctor` citado na docstring de
  `resolve_d2_vtable.py`.** O typedef 1481 não tem `.cctor` (8 métodos,
  nenhum `.cctor`); a âncora 0xe0 foi verificada no próprio OnDestroy
  (0x1d6faec) e no `.cctor` de PWC.GameSceneManager (0x2072548,
  0x20725a0, 0x20725d0). A âncora em si está verificada; só a referência
  ao ".cctor confirmado" é imprecisa quanto a qual .cctor. Sem impacto.
- **Esclarecimento para o agente pai (não é defeito do trabalhador):**
  a tarefa pedia para conferir "`ldr x2, [x8, #0x1b0]` no endereço
  0x1d6fb00" — a carga está em **0x1d6fad0**; 0x1d6fb00 é o site do `bl`
  para `remove_activeSceneChanged`. O trabalhador registra ambos os
  endereços corretamente.

## Pendente para accept

Nada. R1 é fix-up de prosa (uma frase de notes.md) e não bloqueia o
veredito. D1 e D2, os dois fix-ups da Onda A, estão resolvidos como
especificado; o unknown `T024/stage2_invocation_order_runtime_only`
permanece como limitação documentada (a ordem em si é runtime-only por
construção), e os unknowns herdados T022/T023 e runtime validation estão
fora do escopo deste filho.
