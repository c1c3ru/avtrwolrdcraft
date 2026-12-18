# T021/REG-CONTRACTS/ROLLUP — notas (geradas pelo script rollup_verify.py)

Veredito proposto: **accept**. Base viva rev 2355. Checks: 116 total, 0 falhos (nenhum).

## 1. Cobertura da uniao
Imagens 96/96, entradas 120743/120743, tipos 16859/16859; duplicadas nenhuma; perdidas nenhuma.
Por grupo: G1 1 imagens / 36421 entradas / 6305 tipos; G2 17 imagens / 16865 entradas / 2239 tipos; G3 22 imagens / 16864 entradas / 1665 tipos; G4 18 imagens / 16864 entradas / 2606 tipos; G5 19 imagens / 16864 entradas / 1917 tipos; G6 19 imagens / 16865 entradas / 2127 tipos.
Entradas verificadas por item (soma dos result.json dos grupos): 120743. jsonl: 120743 linhas, mdi distintos 0..120742. Grupos conferem com o mapa e com o jsonl por imagem.

## 2. CodeRegistration (0x3f9a2d0)
codeGenModules: 96 slots, 96 distintos, conjunto == 96 modulos do mapa; slot == image_index em 2/96.
genericMethodPointers: 75683 slots, nulos [0]; nao-nulos em exec 75682, distintos 75682.
Caso do slot 0: 241 entradas da genericMethodTable apontam para methodIndex 0, 230 metodos distintos, 226 abstratos, 4 nao-abstratos (todos de mscorlib): System.Array.GetGenericValueImpl (mdi 39699), System.Array.SetGenericValueImpl (mdi 39700), System.Threading.Interlocked.CompareExchange (mdi 41295), System.Threading.Interlocked.Exchange (mdi 41299).
invokerPointers: 16451, nulos 0, em exec 16451, distintos 16451.
reversePInvokeWrappers: 71, em exec 71, nulos 0.
unresolvedVirtualCallPointers: 2701, em exec 2108, nulos 593.

## 3. MetadataRegistration (0x40d10c0)
8/8 pares re-derivados: genericClasses 13115, genericInsts 9494, genericMethodTable 75923, types 46980, methodSpecs 97827, fieldOffsets 16859, typeDefinitionsSizes 16859, metadataUsages 0.
methodSpecs: 97827 entradas, 0 fora de intervalo; genericMethodTable: 75923 entradas, 0 fora de intervalo.

## 4. Rotulos das tabelas (mapa corrigido)
Pares deslocados de uma posicao a partir de pos 72 (par extra, pair_index 8). 7 igualdades re-derivadas: parameters 120178 x 12 B; fields 87759 x 12 B; genericParameters 4000 x 16 B; nestedTypes 5446 x 4 B; interfaces 6404 x 4 B; vtableMethods 221020 x 4 B; interfaceOffsets 18868 x 8 B.
Refinamento em relacao a G2/G3 ('a partir de pos 80'): o par extra esta em pos 72 — o blob de dados dos valores padrao (1339200 B; dataIndex de fieldDefaultValues max 1339112, de parameterDefaultValues max 1338358; strings com prefixo de comprimento (uint comprimido = 2x bytes UTF-8), seguido dos bytes UTF-8 (0x0E so em strings de 7 bytes)). O par 9 (pos 80, 66216 B) e fieldMarshaledSizes: 5518 trios (fieldIndex, typeIndex-byval, size), tipos Boolean/Object, size 4/0/1; fields[a][1] no cluster correspondente em 5518/5518. O mapeamento dos pares 10-18 e identico ao dos revisores.
genericContainers na base 0xbb0e08 (2663 x 16 B; 823 de tipo + 1840 de metodo; owner 2663/2663).
Tabela de 10492 B no offset 0xbae50c (rotulo genericContainers) = genericParameterConstraints: 2623 constraints (soma dos constraintsCount dos 4000 genericParameters); valores em [0,46980).
nestedTypes de verdade na pos 128 (offset 0xbbb478): 5446 entradas, links pai-filho 5446/5446.
Par 30 (pos 248, 7940 B, termina exatamente no EOF) segue sem identificacao definitiva: 1985 valores u32 distintos em [6413, 16737], todos < 16859; nao sao offsets de string (leitura como string da lixo no meio de identificadores) nem ranges (u16,u16) (segundo componente sempre 0); lidos como indices de tipo, dao nomes de tipos genericos/colecoes, mas sem os primitivos comuns. Mapa completo em header_pairs_corrected.json.

## 5. F2 da revisao do G4 — staticConstructorTypeIndices (+112)
- imagem 5 (Unity.Mathematics.dll), slot 67: +112 raw 0x0, addend de relocacao 0x44baf08, resolvido 0x44baf08; 8 primeiros int32 no alvo: [10538, 10543, 10544, 10545, 10546, 10548, 10549, 10550]
- imagem 8 (UnityEngine.CoreModule.dll), slot 26: +112 raw 0x0, addend de relocacao 0x44d6b28, resolvido 0x44d6b28; 8 primeiros int32 no alvo: [11376, 11623, 11624, 11625, 11626, 11627, 11628, 11629]
Apenas as imagens 5 e 8 entre as 96 tem +112 nao-nulo; os demais trailing pointers (debuggerMetadata, moduleInitializer, metadataRegistration, codeRegistration) sao nulos nas 96 imagens.

## 6. Ordem dos slots
Nenhuma regra testada reproduz a ordem (melhor: nome ascendente 17/96). Regras e acertos em slot_order.json.
Tabela final de 96 imagens (slot por imagem) em slot_order.json.

## 7. Ledger de divergencias
Arquivos divergences.json dos grupos: G1 0, G2 0, G3 0, G4 1 (premissa de criterio, nao dado), G5 0, G6 0. Itens consolidados em divergences_ledger.json: L1 criterio §4 item 4 (documentado, emenda recomendada); L2 rotulos do header (documentado, mapa corrigido); L3 D1 do G6 (resolvido); L4 rotulo do G1 (resolvido); L5 F2 staticConstructorTypeIndices (documentado); L6 classe primaria do G4 100% runtime-impl (documentado, cosmetico).

## 8. Limites
- Par 30 (cauda, 7940 B ate o EOF) sem identificacao definitiva; nao afeta o aceite da Onda B (fora do escopo dos contratos por imagem).
- Mapeamento definicao generica -> slots de genericMethodPointers/invokerPointers nao verificado por item (limite ja registrado pelos grupos).
- Nada escrito no GitHub; nenhum codigo do repo lido ou executado.
