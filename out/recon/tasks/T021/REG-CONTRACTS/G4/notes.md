# T021/REG-CONTRACTS/G4 — notas de execucao

Veredito proposto: **accept-partial**.
Imagens: 18; contratos ok: 18; entradas verificadas por item: 16864; ponteiros nulos: 2976 (0 sem explicacao).

## 1. Layout do struct Il2CppCodeGenModule (achado principal)

O aceite (enumeration.md §4 item 1) pressupunha o layout antigo com
`typeDefinitionCount` em +24 e `typeDefinitions` em +32. Nos bytes, +24
nao e a contagem de tipos em nenhuma das 96 imagens (soma 9874 vs 16859
tipos; Unity.Mathematics: +24 = 4480 para 103 tipos) e +32 aponta para
uma tabela de (token, code-pointer), nao de ponteiros de tipo.
O struct real tem 136 bytes (17 qwords): stride 136 confirmado entre
modulos consecutivos (46 pares adjacentes diferem de exatamente 136) e
mv+136 e o modulo seguinte (UnityEngine.UIModule.dll, method count 108).
O layout confere com Cpp2IL Il2CppCodeGenModule.cs Read() para metadata
v31 e com a ordem do inicializador gerado (CodeGen.c). Campos: +0 nome,
+8 methodPointerCount, +16 methodPointers, +24 adjustorThunkCount,
+32 adjustorThunks, +40 invokerIndices, +48 reversePInvokeWrapperCount,
+56 reversePInvokeWrapperIndices, +64 rgctxRangesCount, +72 pRgctxRanges,
+80 rgctxsCount, +88 rgctxs, +96 debuggerMetadata, +104 moduleInitializer,
+112 staticConstructorTypeIndices, +120 metadataRegistration,
+128 codeRegistration. Nao ha typeDefinitions neste Unity.
Consequencia: o item 4 do aceite, como escrito, nao e executavel.
Tipos verificados por via substituta: linha de imagem re-derivada do
metadata, linhas de tipo (nome/namespace, faixa de metodos, soma dos
method_count, tokens 0x02 com RIDs densos 1..N), correlacao
fieldOffsets x field_count (0 divergencias em 16859 tipos no global) e
posse dos tokens nas rgctxRanges de cada modulo.
Isso afeta G1-G6 e o ROLLUP, nao so o G4.

O array codeGenModules (0x4276ef8, 96 slots) NAO esta em ordem de
imagem: cada modulo do G4 aparece exatamente uma vez, mas o slot
difere do image_index em todos os 18 casos (ex.: imagem 2 no slot
54, imagem 9 no slot 12). Isso ja estava registrado pelo filho
CodeRegistration (array_order_is_image_order == false) e o aceite
pede apenas o registro do slot e da comparacao — nao e divergencia.
A ordem derivada aqui confere slot a slot com a lista registrada em
code_registration.json (array_order_image_indices).

## 2. Regra do indice local (hipotese testada)

Para toda entrada: local = method_definition_index - first_method_index
(first = menor mdi da imagem, re-derivado do metadata) coincide com
rid - 1 (rid = token & 0xFFFFFF) e methodPointers[local] == vaddr do
jsonl. Divergencias de indice: 0; methodPointer != jsonl vaddr: 0; delta vaddr - file_offset != 0x4000: 0. Deltas observados (vaddr - file_offset): 16384: 13888.

## 3. Adjustor thunks (+24/+32)

Entradas de 16 bytes (token u32, pad u32 = 0, code pointer). Tokens sao
method tokens da propria imagem, distintos; alvos sao codigo valido
(.text, alinhado a 4). Nenhum alvo coincide com methodPointers[rid-1]
(0/678 na imagem 2): a tabela guarda entry-points distintos dos corpos
em methodPointers. Conteudo misto: thunks ADD+B (ajusta `this` e desvia),
getters minimos LDR+RET e corpos completos (prologo SUB/STP). A regra
exata que decide thunk vs corpo nao foi estabelecida a partir dos bytes;
registrado como observacao, nao como divergencia.

## 4. invokerIndices (+40)

Um int32 por metodo; valores em [0, 16451), sem -1: todo metodo tem um
invoker (por assinatura, compartilhado). Todos os alvos referenciados
em invokerPointers sao codigo valido. Indice 0 e um invoker real,
compartilhado por muitos metodos de assinatura comum.

## 5. rgctx (+64/+72/+80/+88)

pRgctxRanges: entradas (token, start, count); tokens 0x02 (tipos) e
0x06 (metodos) da propria imagem, RIDs dentro dos limites, e intervalos
dentro de [0, rgctxsCount). rgctxs: entradas (u32 type, u32 pad = 0,
u64 data); todos os data pointers resolvem (via relocacao) para .rodata;
tipos de dado observados no G4 agregados em module_contracts.json.

## 6. MetadataRegistration

fieldOffsetsCount = typeDefinitionsSizesCount = 16859 (re-derivados).
typeDefinitionsSizes esta integralmente zerado no arquivo (16859/16859
zeros) — nao utilizavel como cross-check estatico. fieldOffsets
correlaciona perfeitamente com field_count em todos os 16859 tipos.
methodSpecs: entradas de 12 bytes (mdi, classInst|-1, methodInst|-1);
7389 mdis distintos; os 1840 metodos com genericContainerIndex != -1
aparecem todos. genericMethodTable: formato de entrada nao estabelecido
(8-byte (u32,u32) lidos nao batem com definicao generica); nao usado —
methodSpecs basta para 'tem instanciacoes'.

## 7. Nulos

Toda entrada sem ponteiro no modulo foi classificada a partir do
metadata (flags/iflags/genericContainer/tipo declarante) + methodSpecs +
adjustorThunks. Contagens por rotulo em result.json (null_label_counts)
e por imagem em module_contracts.json. Nulos sem explicacao: 0.

## 8. Limitacoes

- Validacao de versao Unity contra runtime: fora do escopo (offline).
- A semantica exata dos stubs da tabela adjustorThunks (thunk vs corpo)
  nao foi estabelecida; apenas a validade estrutural foi verificada.
- typeDefinitionsSizes zerado no arquivo (ver item 6).

