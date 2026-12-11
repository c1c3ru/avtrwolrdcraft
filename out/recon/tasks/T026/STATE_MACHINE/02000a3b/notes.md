# Notas — 02000a3b `<PlayCorutine>d__8` (LevelFountainPlayer) — 2026-12-11

Sub-lote 4, filho 16 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2617, census SHA `b0ad4565698251fa9ab7259d158fef1a473596031a9e0f8515d42267ea25c619`, 37 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a3b.json`, SHA verificado contra a spec: `b0ad4565698251fa9ab7259d158fef1a473596031a9e0f8515d42267ea25c619`.
- Census `.bin`: `out/recon/t026-flow-census/02000a3b.bin`, SHA `79324319e880e5efed40a4ab39a04096273695c8527d01ef1e4f205143287ce4`, igual ao `inspection.sha256` do census (1.108 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelFountainPlayer.cs`, SHA `f25bca88e59c8b79c979ee41547a9508bd40e1d68fddae649a667fc51dbd2375` (1.799 bytes).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `67541d40a4f1cbd29ccd90eff99871383f7adf29ad936a250231efe50ddb98ba`, janela 0x1eef630..0x1eefa84 (1.108 bytes), 277 instruções.

## Cruzamento censo × desassembly — DIVERGÊNCIA D1 (maior do sub-lote)

- Endereços alcançáveis: censo 37/37 presentes no desassembly, mas o window tem 277 instruções — **240 instruções fora do conjunto alcançável**. O censo não segue o jump table (`br x10` em 0x1eef6a8, tabela 0xb55a4a, base 0x1eef6ac); cobre só prólogo + dispatch + retorno false.
- Calls: censo 4/4 (só os 4 BL 0x1b886e8 de lazy-init); window tem **30 BL** (0 BLR) — 26 sites a mais.
- Taken edges: censo 3/3 + BR + RET presentes; window tem o grafo completo de 6 estados.
- O censo é um subconjunto consistente (não bytes falsos), mas confiar em `reachable_instruction_count=37` apagaria a máquina inteira. O array `calls` do result.json vem do window completo (`calls_from_full_window: true`). Maior D1 do sub-lote até aqui (anterior: 020009f7, 72/536).

## Medido

- 6 estados (0–5) + terminal. Dispatch por jump table (cmp #5, b.hi → false; tabela 0xb55a4a, base 0x1eef6ac). Mapeamento estado→bloco **inferido** (ordem de endereço + coerência do grafo de yields, U10): 0→0x1eef6ac, 1→0x1eef720, 2→0x1eef79c, 3→0x1eef7ac, 4→0x1eef87c, 5→0x1eef960.
- Estado 0: som (0x207487c, s0=1.0, w2=0), yield wait(1.0) → 1.
- Estado 1: som (w2=0), 0x1ec0d54 por elemento de `_setEmissionBigParticleSystems` (+0x28), `<i>`=0, yield wait(2.0) → 2.
- Estado 2: `<j>`=0, corpo compartilhado 0x1ec0d88 (ambos os arrays), yield wait(literal 0xb2f000+0xc84, valor **não lido**) → 3.
- Estado 3: 0x1ec0d54 por elemento de ambos os arrays, yield wait(literal 0xb2f000+0xcfc, valor **não lido**) → 4.
- Estado 4: `<j>` += 1; se < 17 → corpo 0x1ec0d88 → 3; se >= 17 → `<i>` += 1; se < 3 → yield wait(2.0) → 2; se >= 3 → bloco final (0x1ec0d88 sobre +0x28), yield wait(2.5) → 5.
- Estado 5: som (w2=1), `_isPlaying` (+0x38) = false, return false. Terminal.
- Ciclo: 3 outer rounds × 17 inner alternações 3↔4. Yields: 5 formas, todas wait objects novos.
- Guardas contados do desassembly: 21 null → 0x1eefa80 (bl 0x1b88980), 6 bounds → 0x1eefa7c (bl 0x1b88988).
- Campos da máquina (owner.cs linhas 8–12): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<i>5__2` +0x28, `<j>5__3` +0x2c. Fábrica `PlayCorutine()` linhas 63–64, privada, sem parâmetros (typo "Corutine" é do fonte). Dono: `_setEmissionParticleSystems` +0x20 (linha 46), `_setEmissionBigParticleSystems` +0x28 (linha 48), `_soundPlayer` +0x30 (linha 50), `_isPlaying` +0x38 (linha 51).

## Resolvidos (metadata_targets do próprio censo)

**Nenhum** — o censo deste filho tem 0 `metadata_targets`. Todos os 4 alvos não-helper estão não resolvidos aqui: 0x207487c ×3, 0x3cd11cc ×5, 0x1ec0d54 ×3, 0x1ec0d88 ×3, mais os helpers IL2CPP.
**Leads para revisão (não evidência deste filho):** 0x207487c = GameSoundPlayer.Play (token 0x06005733, mdi 22322) no censo do irmão 020009f5; 0x3cd11cc = WaitForSeconds..ctor (token 0x060007e5, mdi 87101) em vários censos irmãos. 0x1ec0d54/0x1ec0d88 não resolvidos em nenhum lugar lido até aqui.

## Divergências

- **D1** (maior do sub-lote): gap do censo no jump table — ver cruzamento acima.

## Unknowns

U1–U11 no result.json. Destaques: U4 (4 alvos não resolvidos — censo com 0 metadata_targets), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (mapeamento jump-table + 2 literais de duração não lidos).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
