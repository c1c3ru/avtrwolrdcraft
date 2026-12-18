# T021/REG-CONTRACTS/G2 — notas do trabalhador

Filho `T021/REG-CONTRACTS/G2` da Onda B do T021 (Avatar World RE).
Data: 2026-12-18. Base: índice rev 2355 (fragmento vivo
`~/workspace/avtrwolrdcraft-t026/t021-onda-b/T021-live.json`).
Nenhuma escrita no GitHub; nenhum código do repo executado.
Script: `work/G2/verify_g2.py` (Python stdlib, só leitura).

## Veredito proposto: accept

- 17 imagens, 16.865 entradas verificadas por item (100% do grupo).
- Contratos de módulo: 17/17 completos (nome, contagem, ponteiro).
- `divergences.json`: **vazia** (0 divergências).
- Todas as 2.260 entradas sem ponteiro no módulo foram classificadas,
  nenhuma sem explicação.

## Insumos (SHAs re-conferidos pelo script no início)

- `libil2cpp.so` — SHA `b63661fa…` (74.680.624 B)
- `global-metadata.dat` — SHA `1ea14cf5…` (16.072.324 B)
- `metadata_methods.jsonl` — SHA `7d6a73ce…` (120.743 linhas)
- `module_map.json` (96 imagens), `code_registration.json`,
  `metadata_registration.json`, `groups/G2.json`.

## Método (o que o script faz, por entrada)

1. **ELF**: LOADs lidos do header; todo ponteiro resolvido por
   relocação `R_AARCH64_RELATIVE` (addend) ou qword cru; 477.256 relocs
   RELATIVE. `vaddr → file_offset` por LOAD único — nunca assumido.
2. **Metadata v31**: header lido do próprio arquivo (256 B, 32 pares).
   Linha de método `<7I4H`: nome I[0], declaringType I[1],
   parameterStart I[4], genericContainerIndex I[5], token I[6];
   flags H[0], iflags H[1], slot H[2], parameterCount H[3].
   Linha de tipo `<16I8H2I`: nome I[0], namespace I[1],
   methodStart I[9], methodCount H[0] (índice 16 da tupla), token I[25].
   Linha de imagem `<10I`: nome I[0], typeStart I[2], typeCount I[3].
   (O campo I[3] da linha de método é constante `0x08000000` e não é
   usado; `parameterStart` é I[4] — verificado pelo incremento
   exato `parameterStart(n+1) = parameterStart(n) + parameterCount(n)`.)
3. **Contrato do módulo** (`Il2CppCodeGenModule`: nome +0, contagem +8,
   ponteiros +16): string do nome re-lida dos bytes e comparada;
   contagem comparada com o mapa E com a linha de imagem do metadata E
   com o número de entradas do jsonl; ponteiro `methodPointers`
   comparado com o mapa. 17/17 OK.
4. **Slot no array `codeGenModules`**: array re-derivado das
   relocações (96 slots, 96 distintos, conjunto == conjunto dos
   96 módulos do mapa). Cada módulo do G2 é alvo de exatamente 1 slot.
   **Em nenhum dos 17 casos o slot == image_index** — a ordem do array
   não é a ordem das imagens (confirmado pelo `code_registration.json`,
   que lista a mesma ordem; conferência independente OK).
   Slots (ver `module_contracts.json`): mscorlib 90, websocket-sharp 95,
   Unity.Services.Authentication 72, IMGUIModule 29, System.IO.Compression 15,
   System.Drawing 14, System.Xml.Linq 20, UnityWebRequestModule 59,
   AnimationModule 22, Purchasing.Common 7, TLSModule 49,
   Core.Configuration 75, MemoryProfiler 68, Burst.Unsafe 64,
   Purchasing.AppleCore 37, LowLevel.ILSupport 66,
   Core.Environments.Internal 78.
5. **Tipos**: soma dos `methodCount` dos tipos da imagem ==
   `method_count`; os intervalos `[methodStart, methodStart+count)` dos
   tipos cobrem `[first_method_index, first_method_index+count)`
   contiguamente, sem buraco nem sobreposição. `type_start`/`type_count`
   conferem com a linha de imagem do metadata. 17/17 OK.
6. **Por item** (16.865 entradas): para cada entrada, re-derivados das
   tabelas token, declaring_type (namespace + nome), nome e
   parameter_count — 0 divergências. `file_offset` re-derivado por
   entrada via LOAD; **delta `vaddr − file_offset == 0x4000` em todas
   as entradas com vaddr** (segmento exec). Checado
   `methodPointers[method_definition_index − first_method_index] ==
   vaddr` — 14.605/14.605 conferem; ponteiros 4-alinhados e no segmento
   exec; 0 vaddrs duplicados dentro de cada imagem.
7. **Regra do índice local (hipótese → confirmada)**: além do índice
   `mdi − first_method_index`, o token rid (`token & 0xffffff`) é denso
   `1..N` por imagem e `rid − 1` coincide com o índice local em todas
   as entradas (0 divergências `token_rid_not_dense`). A regra vale
   para o grupo G2; é a mesma usada pelo `bounded_disassembly` do
   `recon_il2cpp.py` (slot `rid − 1`).

## Classificação das 2.260 entradas sem ponteiro

Nenhuma divergência sem explicação. Contagens em `result.json` e
detalhe por entrada em `classification.json`.

| Classe | N | Evidência |
|---|---|---|
| `abstract` | 647 | `flags & 0x400` (métodos de interface / abstratos — sem corpo) |
| `generic_type_method` | 1.230 | tipo declarante no conjunto de tipos genéricos (ver abaixo) |
| `generic_method` | 247 | definição de método genérico, container verificado |
| `runtime_impl+generic_type_method` | 66 | `iflags == 3` (Runtime) + tipo genérico |
| `abstract+generic_type_method` | 46 | abstrato + tipo genérico |
| `generic_method+generic_type_method` | 11 | método genérico de tipo genérico |
| `abstract+generic_method` | 13 | método genérico abstrato (interfaces) |

Total: 647 + 1.230 + 247 + 66 + 46 + 11 + 13 = 2.260. ✓

### Regra estrutural encontrada (cross-tab, `result.json`)

- Ponteiro presente + tipo declarante genérico: **0**
- Ponteiro presente + tipo não-genérico: 14.605
- Ponteiro nulo + tipo genérico: 1.353
- Ponteiro nulo + tipo não-genérico: 907

**Em G2, nenhum método de tipo genérico tem ponteiro no módulo.**
O código desses métodos vive por instanciação em
`genericMethodPointers`, via `methodSpecs` → `genericMethodTable`
(compartilhamento genérico: várias instanciações compartilham um
mesmo ponteiro — ex.: `List`1.Add` tem 635 specs e 140 ponteiros
distintos). O conjunto de tipos genéricos (823) e de métodos
genéricos (1.840) veio da tabela `genericContainers`, e o conjunto
de métodos bate **1:1** com as linhas de método com
`genericContainerIndex != -1` (0 divergências, checado nas 120.743
linhas). Isso inclui tipos aninhados que capturam os parâmetros do
tipo genérico externo (ex.: `Enumerator` de `List`1`), que estão no
conjunto mesmo sem `` ` `` no nome — o nome com backtick NÃO é
critério confiável (609/823 têm backtick; 214 não).

### Subcasos verificados dentro das classes

- `generic_type_method` (1.353): **todas** têm ≥ 1 `methodSpec` e ≥ 1
  entrada em `genericMethodTable`; 1.307 têm ≥ 1 ponteiro de código
  distinto em `genericMethodPointers` (mediana 3, máx. 596). As 46
  restantes são **exatamente** as 46 abstratas (`abstract+
  generic_type_method`) — sem corpo por definição. Nenhum caso com
  0 specs.
- `generic_method` (271): 254 têm ≥ 1 instanciação com código.
  As 17 restantes apontam **todas** para `genericMethodPointers[0] =
  0x0` — o **único** slot nulo de todo o array de 75.683 entradas
  (validação independente em `code_registration.json`: 75.682
  não-nulos). São: `System.Array.Get/SetGenericValueImpl` e
  `System.Threading.Interlocked.CompareExchange/Exchange` (intrínsecos
  de runtime, flags comuns `0x83`/`0x96`, sem marca de abstrato ou
  runtime) e 13 métodos genéricos de interfaces
  (`INetworkHandler`, `IApiClient`, `IJwtDecoder` — abstratos).
  Em todos os 17 o `invokerPointers` correspondente existe e é
  executável. Interpretação: instanciação registrada, sem corpo
  gerado (intrínseco de runtime / método de interface); o invoker
  existe para o caminho de chamada. Documentado, não forçado:
  o motivo "sem corpo gerado" é inferência a partir do slot nulo +
  invoker presente, não leitura de flag.

## Correção de rótulo encontrada (registrada, não bloqueadora)

Em `tables_verification.json` os rótulos `genericContainers` (offset
12248332) e `nestedTypes` (offset 12258824) estão trocados em relação
aos bytes: a tabela de containers genéricos — stride 16,
`(ownerIndex, type_argc, is_method, genericParameterStart)` — está na
base **12258824** (42608 B = 2.663 entradas exatas). Prova: as
entradas 120/121/122 têm `ownerIndex` 37010/37013/37102, exatamente os
`mdi` de `String.Join/JoinCore/Create`, cujas linhas têm
`genericContainerIndex` 120/121/122, com `is_method = 1` e `argc`
corretos; e o conjunto de métodos derivado dela bate 1:1 com as
linhas de método (acima). O rótulo do header na posição 112 (offset
12248332, 10.492 B) corresponde a outra tabela (não usada aqui).
O ROLLUP deve levar isso em conta ao reler os rótulos.

## Estruturas de apoio usadas (todas re-lidas dos bytes)

- `codeGenModules`: array em `0x4276ef8`, 96 slots (ver §4).
- `genericMethodPointers` em `0x403d3a8` (75.683; 75.682 não-nulos).
- `invokerPointers` em `0x3f9a358` (16.451; todos não-nulos).
- `genericMethodTable` em `0xd34124` (75.923 × 16 B:
  `genericMethodIndex → methodSpecs`, `methodIndex →
  genericMethodPointers`, `invokerIndex → invokerPointers`,
  `adjustorThunkIndex`).
- `methodSpecs` em `0xc15780` (97.827 × 12 B).
- `genericContainers` na base 12258824 (ver correção acima).

## Artefatos (`~/workspace/avtrwolrdcraft-t026/t021-onda-b/work/G2/`)

- `result.json` — agregados, veredito `accept`, cross-tab, SHAs.
- `module_contracts.json` — contrato por imagem (struct, slot,
  tipos, contagens por imagem).
- `divergences.json` — lista vazia `[]`.
- `classification.json` — as 2.260 entradas sem ponteiro, uma a uma,
  com classe e evidência (instanciações genéricas incluídas).
- `verify_g2.py` — script gerador (reexecutável).
- `verify_log.txt` — log da execução.
- `notes.md` — este arquivo.
