# Notas — 02000a60 `<ImagesAnimation>d__26` (LevelTelevision)

## Medido nesta rodada (2026-12-11)

- Base: main HEAD 9491571f, tasks.json revisão 1919, spec tdi 2654, disposição required_historical_169, estado pending.
- Census `.json` SHA verificado contra a spec: `3793aa700ae91f81822a8206c2c5560a8cdc469b2419a9e5924001ffdbc3e692` (MATCH).
- Census `.bin` SHA verificado contra o census `.json` (`inspection.sha256`): `732776d190fa53b8df0fe86dd536d7d78d2866239adf6cb50d2060064788639f` (MATCH, 216 bytes).
- Owner `.cs` SHA: `52d3676f70eb8191aff2116a1bf724b51e1deff3f4313ca27a04ffd6251b4875` (3.406 bytes).
- Disassembly (capstone 5.0.7): `move-next.asm.txt` SHA `59f3389f2640cb7f3bd4ca09138c00f94fc6357d52165d91d944498ee7ad30c9`, 54 instruções, janela 0x1ef7d8c..0x1ef7e64 (216 bytes).

## Cross-check (census × desassembly independente)

- Endereços alcançáveis: 54/54.
- Calls: 5/5 (5 BL, 0 BLR).
- Taken edges: 12/13 (+1 RET, alvo nulo). Sem divergência — **cobertura total, sem D1 nem D2**.

## Grafo medido

- Dispatch encadeado (sem jump table): `cmp #2; b.eq` → reset; `cmp #1; b.eq` → incremento; `cbnz` → return false. Estados 0 e 2 compartilham o bloco de reset.
- Bloco de reset (estados 0 e 2): state=-1; contador `<i>5__2` (+0x28, owner.cs linha 12) = 0; se `<>4__this` nulo → sink null (branch incondicional).
- Bloco de incremento (estado 1): state=-1; contador += 1; se `<>4__this` nulo → sink null.
- Corpo compartilhado: se contador >= `_onSprites.Length` ([x9,#0x18]) → yield null, estado 2 (reinicia na próxima frame); senão `set_sprite(_onSprites[contador])` em `_screenImage` (+0x60, owner.cs linha 48) → yield **o mesmo objeto** `_waitBetweenFrames` (+0xA0, readonly WaitForSeconds, linha 63), estado 1.
- **Yield compartilhado**: `_waitBetweenFrames` é reutilizado em todas as frames — NÃO há alocação por yield (nenhum 0x1b88970 nem WaitForSeconds..ctor na janela). Primeiro filho do sub-lote com esse padrão.
- Animação em loop infinito: frames 0..length-1, um yield null, reinício (estado 2 → reset). Sem estado terminal (U7).
- Guards: 4 null → sink 0x1ef7e5c (bl 0x1b88980), contados do desassembly. **Bounds guard PRESENTE**: 1 edge (`b.hs` em 0x1ef7df8) → sink 0x1ef7e60 (bl 0x1b88988) — só alcançável com contador negativo (o `b.ge` já trata contador >= length); na prática código defensivo morto, pois o contador começa em 0 e só incrementa.
- Sem lazy-init BLs no prólogo (nenhum 0x1b886e8 nesta janela).
- Fields da máquina (owner.cs linhas 9–12): <>1__state +0x10, <>2__current +0x18, <>4__this +0x20, `<i>5__2` +0x28. Factory `ImagesAnimation()` linhas 96–97, private, sem parâmetros.

## Resoluções (census metadata_targets — sempre verificar antes de escrever U4)

- **O único alvo não-helper RESOLVIDO**: SpriteRenderer.set_sprite 0x3cd6428 (0x060008cf, mdi 87335) ×1.
- Helpers: 0x1b88694 ×2, 0x1b88980 ×1, 0x1b88988 ×1.

## Divergências

- Nenhuma (primeiro contrato; census completo).

## Unknowns

- U1 (helper 0x1b88980), U2 (helper 0x1b88988 — PRESENTE aqui, 1 site), U3 (semântica do yield compartilhado), U4 (efeitos do set_sprite + duração do _waitBetweenFrames), U5 (regiões de exceção), U6 (write barrier 0x1b88694), U7 (StopCoroutine/destruição do host — sem estado terminal), U8 (factory/ctor/Dispose/Current/Reset — só nomes; quem chama a factory é UNKNOWN), U9 (T022–T025), U10 (tamanho de _onSprites e duração de _waitBetweenFrames, valores NÃO lidos), U11 (cobertura global: 1 de 449 máquinas).

## Entregáveis

- `result.json`, `notes.md` (este arquivo), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- Claim: worker `batch-01-sub-batch-4-child-20-of-20`, estado proposto `NOT YET DONE in this run — awaiting independent review`.
