# Notas — filho 9/9: `0200181c` — `<Start>d__1`

Data: 2026-12-11. Autor: sub-lote 9 do T026, lote 1. Base: main HEAD `9491571f`, `tasks.json` revisão 1919.

## Evidência (baixada e verificada nesta rodada)

| Artefato | SHA-256 | Bytes | Verificação |
|---|---|---|---|
| `out/recon/t026-flow-census/0200181c.json` | `bf3c705e1328f36071fd2ce6c84c91e2051b7bcea63d0950a7af7fb9c585646a` | 7.077 | confere com a spec (`t026_proposed_tasks.json`) |
| `out/recon/t026-flow-census/0200181c.bin` | `4c2d6f511dcf08eb80be911407b63eaf1415345f25e37f72301475b0fd3ca61e` | 104 | confere com o `inspection.sha256` do census |
| `out/cpp2il/DiffableCs/Assembly-CSharp/PWC/Level/Maker/LevelMakerSplitLevelCanvas.cs` | `cfca955f8994fc7dc219041b30f76faad687d38d92b4fd6acc9852fa7f2d8e71` | 1.332 | lido; classe `d__1` linhas 6–41 |
| `move-next.asm.txt` (capstone 5.0.7, gerado aqui) | `c520d7d2ae6a52bc1cc6cc61b043894c73ef04fb081910e823a82f7525df67b9` | 713 | 26 instruções lineares — idênticas ao census |
| `result.json` | `3a6792b3f817ae393534e1002cd049cbfdd29ddfffe114fb04d4fae74fc1abec` | — | JSON válido, ordenado/indentado |
| `tasks-1919.json` (fila, rev 1919) | `860d3e96b154e3dee48243d5f2ba1fb7e7ee00fccaf18c870c97092b6a100502` | 4.125.608 | filho `pending`, deps T022–T025, attempts=[], lease=null, review=null |

Nota: o `bytes: 104` da spec é o tamanho da janela de inspeção (`.bin`), não do `.json` — o `.json` tem 7.077 bytes e seu SHA confere exatamente com a spec.

## Cruzamento — match exato, sem divergências

- **26/26 endereços, 3/3 calls, 5/5 taken edges, zero instruções extras.** `divergences: []`.
- Janela `0x2385adc..0x2385b44` (104 bytes), `bounded_flow_only`.

## O que foi medido

- **Só 2 estados (0 e 1).** Despacho: `cmp #1` / `b.eq` estado 1 (0x2385aec → 0x2385b18); `cbnz` → `return false` (0x2385af0 → 0x2385b34). Qualquer outro estado (incl. -1 após completar) retorna `false`.
- **Estado 0:** `Current=null` (store pré-indexado em 0x2385af4, write barrier em 0x2385b08), `state=-1` em 0x2385b04 **antes** da barreira, depois `state=1` em 0x2385b10, `return true`. **Único yield do ciclo de vida inteiro: um yield null (um frame).**
- **Estado 1:** `state=-1` em 0x2385b20 antes de tudo; `<>4__this` nulo → helper (cbz 0x2385b24); `_dataButton` nulo → helper (cbz 0x2385b2c); senão `LevelMakerSplitLevelDataButton.Select()` (0x2385dcc, token `0x06008b07`, mdi 35590, 0 params — metadados do próprio census) e `return false`. O valor de retorno de Select() é descartado.
- **Calls:** só 3 sites — write barrier `0x1b88694` (0x2385b08), Select `0x2385dcc` (0x2385b30), helper de nulo `0x1b88980` (0x2385b40, última instrução da janela, entrado de 2 cbz).
- **Ausências medidas:** nenhum BL de lazy-init `0x1b886e8` (zero sites), nenhum helper de guarda `0x1b8885c`, nenhum alloc, nenhum `WaitForSeconds`, nenhum delegate/BLR, nenhuma região de exceção.
- **Cpp2IL:** classe `d__1` linhas 6–41, **só 3 campos** (linhas 8–10: `<>1__state` 0x10, `<>2__current` 0x18, `<>4__this` 0x20 — público); get_Current Length 8 linhas 15/21; `.ctor` linha 25; MoveNext linha 27; get_Current linhas 30/33; Reset linha 36; Dispose linha 39. O dono declara `_dataButton` (offset 0x20, linha 44) e `Start()` com `[IteratorStateMachine(typeof(<Start>d__1))]` linhas 48–49 — é uma coroutine de `MonoBehaviour.Start`: o motor chama Start() uma vez quando o behaviour ativa.
- **Detalhe de offset (não confundir):** `<>4__this` está em offset 0x20 **no iterador**, e `_dataButton` está em offset 0x20 **no dono** — objetos diferentes. O load em 0x2385b28 lê `[<>4__this, #0x20]` = `this->_dataButton`.
- **O ponteiro `_dataButton` é relido no resume** (0x2385b28) — não é cacheado do estado 0 (o estado 0 nunca o toca).

## Ciclo de vida completo (2 frames)

Frame do Start: estado 0 → yield null. Próximo frame: estado 1 → `Select()` → `return false`. É um padrão "adiar o Select por um frame". O tempo total de vida é 2 frames, inteiramente dirigido pelo scheduler/host.

## Subtleza registrada (U10) — cbz é ponteiro cru, não fake-null do Unity

Os dois guards de nulo são `cbz` de ponteiro cru, **não** chamadas a `Object.op_Equality`. Um objeto Unity destruído (fake-null) ainda tem ponteiro nativo não-nulo — o `cbz` não o pegaria, e `Select()` seria chamado num `_dataButton` destruído. Se `_dataButton` pode ser destruído entre o yield e o resume (um frame) não está em evidência local, e não existe nenhum guard `op_Equality` nesta janela. Registrado como unknown explícito (U10), não como afirmação.

## Contrato

- `result.json`: 10 transições (T0–T9), 11 unknowns (U1–U11), 3 campos, 3 calls por site.
- `claim.json`: `contract_complete_for_scope; awaiting independent review before done`.
- Transições: T0 Start() (factory), T1 ctor, T2 prólogo+dispatch, T3 estado 0, T4 estado 1, T5 other-states, T6 epílogo, T7 helper de nulo, T8 Dispose, T9 get_Current+Reset.
- Unknowns: U1 helper de nulo, U2 regiões de exceção/corpos completos, U3 scheduler, U4 corpo de Select(), U5 helper de write barrier + método em 0x2385b44, U6 (slot vazio — nenhum outro helper nesta janela), U7 stop/cancel/host, U8 factory/ctor/Dispose/Current/Reset, U9 dependências T022–T025, U10 ponteiro cru vs fake-null, U11 cobertura global (1/449).

## Pendências / para o revisor

1. Re-checar **no `.bin` diretamente**: o despacho de 2 estados (`cmp #1` / `b.eq` / `cbnz`) e a ausência de qualquer outro estado; o único yield null (Current=null com write barrier, state 1, return true); o site de Select() e seus dois guards `cbz`; a subtleza do ponteiro cru vs fake-null (U10).
2. Factory/ctor/Dispose/get_Current/Reset: só declarações Cpp2IL — nada afirmado sobre corpos (U8). Dispose **não** é afirmado como um único `RET`; Reset **não** é afirmado como throw de `NotSupportedException`.
3. Nada enviado ao GitHub; nada marcado done — revisão independente pendente.
