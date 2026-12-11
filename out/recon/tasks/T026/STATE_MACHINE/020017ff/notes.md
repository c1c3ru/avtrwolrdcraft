# Notas — filho 8/9: `020017ff` — `<AnimateItemsToLevelMakerMenu>d__13`

Data: 2026-12-11. Autor: sub-lote 9 do T026, lote 1. Base: main HEAD `9491571f`, `tasks.json` revisão 1919.

## Evidência (baixada e verificada nesta rodada)

| Artefato | SHA-256 | Bytes | Verificação |
|---|---|---|---|
| `out/recon/t026-flow-census/020017ff.json` | `616289312381b292f69788464cf554659592eff9ccac06ee42e7c3e42e3dc8e0` | 21.616 | confere com a spec (`t026_proposed_tasks.json`) |
| `out/recon/t026-flow-census/020017ff.bin` | `ba686961d4dc0c87894625ce651fcff63f9c9e0928f1b1db721687a1c8153546` | 4.044 | confere com o `inspection.sha256` do census |
| `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/Maker/LevelMakerItemsMenuUtils.cs` | `36e8c0d6f000b689b3c4d8fbceabedab9488c0c90f0375bb853c79f8d4e05617` | 5.223 | lido; classe `d__13` linhas 48–95 |
| `move-next.asm.txt` (capstone 5.0.7, gerado aqui) | `0a91ac533968812598beae61118f670a4c57582c193e7829676f6d6e9409b4be` | 28.644 | 1011 instruções lineares, sem UDF, sem BLR, sem alvo fora da janela |
| `result.json` | `b562bd0d452d0f74980133d8fcf0719fb26eaaba6bafb09da7b4b530388220db` | — | JSON válido, ordenado/indentado |
| `tasks-1919.json` (fila, rev 1919) | `860d3e96b154e3dee48243d5f2ba1fb7e7ee00fccaf18c870c97092b6a100502` | 4.125.608 | filho `pending`, deps T022–T025, attempts=[], lease=null, review=null |

## Achado central — gap de cobertura do censo (divergência registrada, não `[]`)

O census cobre só **100 instruções alcançáveis em 3 regiões** (prólogo/despacho `0x2377990–0x2377aec`, default `0x23787d8–0x23787dc`, cauda `0x2378930–0x2378954`), 21 calls (todos init BLs `0x1b886e8`) e 3 taken edges. Motivo: o despacho é um switch via `br x10` (tabela de jump em `0xb56984`, `.rodata`, ausente localmente) — o censo não segue o branch indireto.

O desassembly linear independente dá **1011 instruções, 158 BLs**. Cruzamento: **censo 100/100 endereços presentes, 21/21 calls presentes, 3/3 taken edges presentes; extras: 911 instruções e 137 calls fora do censo**. Nenhuma afirmação do censo é contradita; o censo é um subconjunto. O contrato foi construído a partir do desassembly, com o cruzamento do censo cobrindo só as suas 100 instruções. A divergência está em `result.json.divergences[0]` (kind `census_coverage_gap`).

## O que foi medido

- **Janela:** `0x2377990..0x237895c`, `bounded_flow_only`.
- **4 estados (0–3)**, despacho `cmp #3` / `b.hi` default → `return false`; 4 entradas de case com `state=-1`.
- **A `0x2377af0`** (estado 0): setup — aloca closure `<>8__2` (+0x48), captura gameObject, `safeTweenTarget` (+0x50), `safeTweenId` (+0x58), `spawnPosition` (+0x5C), clamp de `delayBeforeStart` (+0x28) entre `.rodata` não lido `0xb2fdfc` e 3.0f (`fmin` + `fcsel pl`; NaN → 3.0f; valor clampado é reescrito em +0x28) — depois yield `WaitForSeconds(duração)`, `state=1`.
- **B `0x2377f68`** (estado 1): cria `waitDelay` (+0x68, WaitForSeconds com `.rodata` `0xb2ff00`); checagens → região de loop `0x2378880`.
- **Região de loop `0x2378880–0x237892c`** (código compartilhado): `i=0` reset na entrada `0x2378880`; head `0x2378888`: `i >= count` → yield estado 3 (WaitForSeconds novo, `.rodata` `0xb30110`); senão aloca closure `<>8__1` (+0x38), `i <= 9` → yield estado 2 (`Current=waitDelay`); senão yield estado 3.
- **C `0x2378098`** (estado 2, `state=-1` em `0x23780a0`): corpo por item (getter `0x2cf044c` com índice `i` em +0x78, check `op_Equality` null, `get_gameObject`, call de tween `0x25bb4d4`, etc.), `i++`, volta ao loop head `0x2378888`.
- **D `0x237834c`** (estado 3): checagens → cauda compartilhada `0x2378748` → `return false` (terminal).
- **Máximo 10 itens (i=0..9) no estado 2**, depois estado 3 → `false`. Os dois únicos stores de estado no yield são `0x2377f60` (w0=1, corpo A) e `0x2378928` (w8=2 ou 3, região de loop).
- **Todos os yields carregam WaitForSeconds, nunca null** — estado 0 (delay clampado), estado 2 (`waitDelay`), estado 3 (wait novo, `.rodata` `0xb30110`).
- **Calls:** 158 sites, 40 alvos distintos — recontados do desassembly: `0x1b886e8` ×47 (21 no prólogo + 26 nos corpos), `0x1b8885c` ×38, `0x1b88694` ×11, `0x1b88970` ×8, `0x3ccab90` ×6, `0x3cd4584` ×3, `0x3cd11cc` ×3, ×2: `0x339a46c`, `0x3f313b0`, `0x3cc79b8`, `0x3cc84e4`, `0x32cd13c`, `0x236deb8`, `0x3cc84a8`, `0x2373a54`, `0x3ca5b88`; ×1: demais (incl. `0x1b88980` ×1). A lista `calls` do `result.json` foi gerada por script a partir do `move-next.asm.txt` (regex `^0xADDR: bl #0xTARGET`), não transcrita à mão.
- **Helper de nulo:** único site `0x2378958` (BL `0x1b88980`, última instrução da janela), entrado de **41 sites `cbz`** (recontados com `grep -c`).
- **Mapeamento de destinos** verificado programaticamente: `0x2378594` ← só `0x2378024` (B); `0x2378668` ← só `0x23783d4` (D); `0x23786f8` ← só `0x23784e0` (D); `0x23787e0` ← só `0x23785e8` (sub-caminho de B); `0x2378880` ← `0x2378094` (B) e `0x2378664` (sub-caminho de B); `0x2378888` ← só `0x2378348` (C); `0x2378748` ← `0x2378590`, `0x23786bc`, `0x23786f4` (todos D); `0x23787d8` ← só `0x2377ad4` (dispatch); `0x2378930` ← `0x2377f64` (yield de A) e `0x23787dc`.
- **Cpp2IL:** classe `d__13` linhas 48–95, **14 campos** (linhas 50–63); get_Current Length 8 linhas 67/73; `.ctor` linha 78; MoveNext linha 80; get_Current linhas 83/86; Reset linha 89; Dispose linha 92; factory **estática** `AnimateItemsToLevelMakerMenu(GameObject, List<String> prefabGuids, string packName, float delayBeforeStart)` linhas 111–112; `TryAnimateItemsToLevelMakerMenu` linha 148 (fora da janela).
- **Identidades de calls verificadas a partir de censos irmãos no disco:** `0x3cd11cc` = `UnityEngine.WaitForSeconds..ctor`, token `0x060007e5`, mdi 87101, 1 param (censos de 02001743 e 0200175c); `0x3cc84a8` = `Component.get_transform`, `0x060006e6`, mdi 86846; `0x3cd4584` = `Transform.get_position`, `0x06000875`, mdi 87245; `0x3ccb8d8` = `Object.op_Equality`, `0x060007c6`, mdi 87070; `0x3ccab90` = `Object.op_Inequality`, `0x060007c7`, mdi 87071; `0x3cc84e4` = `Component.get_gameObject`, `0x060006e7`, mdi 86847 (censo de 02001793); `0x2cf044c` sem metadados (também NO-METADATA no censo do filho 7). Demais alvos não resolvidos (U4).

## Mapeamento estado→case: inferido, não lido da tabela (U10)

Os bytes da jump table em `0xb56984` não estão em evidência local. A atribuição A=0, B=1, C=2, D=3 apoia-se na cadeia de yields (A é o único corpo que dá yield com estado 1; B cria o `waitDelay` usado só pelo yield de estado 2; C é o corpo por item; D é terminal) + ordem crescente de endereços das entradas (layout típico de switch denso). Registrado como unknown explícito (U10) e item do review_gate; a tabela não é afirmada como lida.

## Correções feitas durante a verificação (recontagem, não confiança cega)

Ao verificar cada endereço citado contra o desassembly, estes erros da primeira redação foram corrigidos no `result.json` final:

- `0x3cc79b8`: segundo site é `0x2377b88` (estado 0), não `0x23787c8`.
- `0x3ca5b88`: sites `0x2378744` e `0x237887c` (não `0x2378844`).
- `0x2373a54`: sites `0x2378660` e `0x23786f0` (não `0x237865c`/`0x23786e4` — esses são `mov w1`).
- `0x32cd13c`: sites `0x2377c68` e `0x2378314` (não `0x2377c9c`/`0x23782a0`).
- `0x339a46c`: sites `0x2377b10` e `0x23788b4` (não `0x2377b08`/`0x23788a8`).
- `0x3f313b0`: sites `0x2377b5c` e `0x2377b78`; e é o **primeiro** resultado que vai para `[closure,#0x18]` (0x2377b64), não o segundo — o segundo vai para `0x3cc79b8` em `0x2377b88`.
- `0x236deb8`: sites `0x2377d7c` e `0x2378428` (não `0x2377e90`).
- `0x3ccab90`: sites `0x2377d24`, `0x2377e28`, `0x2378020`, `0x23783d0`, `0x23785e4`, `0x23786b8` (não `0x2377bb8`/`0x2377d30`/`0x23783a0`).
- `0x3cc84a8`: `0x2378080`, `0x237861c`; `0x3cd4584`: `0x2377ec4`, `0x237808c`, `0x2378628`; `0x3cd11cc`: `0x2377f48`, `0x2377f90`, `0x23788f8` (todos off-by-4/12 na primeira redação).
- `0x1c6e4e8`: `0x2377c94` (não `0x2377ca0`); `0x236ded4`: `0x2377dd4` (não `0x2377e7c`); `0x206d4bc`: `0x2377f10` (não `0x2377e40`); `0x1c77f90`: `0x2378284`; `0x1d91670`: `0x2378290`; `0x2889b60`: `0x23782c8`; `0x1d93fa4`: `0x23782dc`; `0x1d93e90`: `0x2378328`; `0x2081dbc`: `0x2378840` (não `0x23787f4`).
- T3(d): o GOT do alloc é `0x41ac000+0xeb0` e o do `.ctor-shape 0x32cd13c` é `0x41db000+0xd80` (atribuição invertida na primeira redação).
- T3: adicionado o passo (f2) — call `0x206d4bc` em `0x2377f10` (x0 da cadeia estática, s0 = spawnPosition.x, s1 = K) — estava ausente da sequência.
- T6(d): os floats em `[closure,#0x1c]/#0x24` vão para o **closure** `<>8__1`, não para o item (x21 é o closure nesse ponto); o item só é lido como argumento nas calls.

Verificação final: todos os 374 `evidence_sites` do `result.json` existem como instruções no `move-next.asm.txt` (exceto as 9 referências `owner.cs:*`, esperadas); o único endereço em prosa fora da janela é `0x237895c` (próximo método, descrito como fora da janela).

## Contrato

- `result.json`: 14 transições (T0–T13), 11 unknowns (U1–U11), 14 campos, 158 calls por site com tag de corpo (prologue / A / B / C / D / loop region / shared tail / epilogue).
- `claim.json`: `contract_complete_for_scope; awaiting independent review before done`.
- Transições: T0 factory, T1 ctor, T2 prólogo+dispatch, T3 estado 0, T4 estado 1, T5 loop region, T6 estado 2, T7 estado 3, T8 cauda compartilhada, T9 epílogo, T10 other-states, T11 helper de nulo, T12 Dispose, T13 get_Current+Reset.
- Unknowns: U1 helper de nulo, U2 helper de guarda, U3 scheduler, U4 corpos dos callees + `.rodata` + predicados internos (U4-inner), U5 regiões de exceção/corpos completos, U6 helpers, U7 stop/cancel/host, U8 factory/ctor/Dispose/Current/Reset, U9 dependências T022–T025, U10 mapeamento da jump table, U11 cobertura global (1/449).

## Pendências / para o revisor

1. Re-checar **no `.bin` diretamente** (o census não confirma): os quatro corpos de case e o mapeamento estado→case (tabela em `0xb56984` não lida — U10); o cap de lote (i<=9 → estado 2, i>=10 → estado 3) e a consequência de no máximo 10 itens; o clamp do delay inicial (`fmin` 3.0 / `fcsel pl` vs `.rodata` `0xb2fdfc` não lido).
2. Factory/ctor/Dispose/get_Current/Reset: só declarações Cpp2IL — nada afirmado sobre corpos (U8). Dispose **não** é afirmado como um único `RET`; Reset **não** é afirmado como throw de `NotSupportedException`.
3. Nada enviado ao GitHub; nada marcado done — revisão independente pendente.
