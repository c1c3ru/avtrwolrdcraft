# Notas — 02000a00 `<Blink>d__9` (LevelSecretBushManager) — 2026-12-11

Sub-lote 4, filho 11 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2558, census SHA `d138480b0b6bdd5c770009417b7d05a73cf371d94522b07763513818267975b8`, 260 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a00.json`, SHA verificado contra a spec: `d138480b0b6bdd5c770009417b7d05a73cf371d94522b07763513818267975b8`.
- Census `.bin`: `out/recon/t026-flow-census/02000a00.bin`, SHA `ee0784a0057b2c4cbcc8050953c55e2ae6215e1592c081844645bbf50dd74a89`, igual ao `inspection.sha256` do census (1.184 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelSecretBushManager.cs`, SHA `5468b7e829789e934bee03a32edbbc89913f942fa33b1fcddc4df282b2783b57` (2.047 bytes).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `51a5acd7988874fbcc0c88b7f4efc3b2f5f857adc477a493a1491973e9c7d69d`, janela 0x1edc328..0x1edc7c8 (1.184 bytes), 296 instruções.

## Cruzamento censo × desassembly — DIVERGÊNCIA D2 (nova)

- Endereços alcançáveis: censo 260/260 presentes no desassembly, mas o window tem 296 instruções — **36 instruções fora do conjunto alcançável do censo**: os 8 `b` incondicionais do dispatch de landing pads (0x1edc660..0x1edc67c), o primeiro sub-bloco finally (0x1edc680..0x1edc6e4) e os dois `mov x21,x0` de entrada alternativa (0x1edc72c, 0x1edc798).
- Calls: censo 51/51 presentes; window tem **57 BL** (0 BLR) — 6 sites a mais, todos no primeiro sub-bloco finally (0x1edc690, 0x1edc698, 0x1edc6ac, 0x1edc6b8, 0x1edc6d8, 0x1edc6e4).
- Taken edges: censo 31/31 + 1 RET presentes; window tem 43 taken + 1 RET — 12 edges a mais, todos na região finally.
- O censo é um subconjunto consistente (não bytes falsos), mas confiar em `reachable_instruction_count=260` apagaria a região finally inteira. O array `calls` do result.json vem do window completo (`calls_from_full_window: true`). D2 é um tipo novo vs D1 (jump table): aqui o gap é a região de exception/finally landing pads, que a extração de fluxo não segue (`exception_edges_recovered=false`).
- Correção de ferramenta nesta rodada: `build_contract.py` agora mescla os `metadata_targets` do censo (por site) na lista full-window — sem isso, os 6 sites resolvidos deste filho seriam perdidos no result.json. Os filhos D1 anteriores não são afetados (censos com 0 `metadata_targets`); seus result.json não foram regenerados.

## Medido

- 2 estados (0, 1) + terminal. Slot de enumerador struct de 24 bytes em sp+0x20, zerado no prólogo.
- Estado 0: loop A (turn-off) sobre `_levelToggleableSprites` (+0x28, List<LevelToggleableSprite>, owner.cs linha 47): por item, 0x24f0700, set_enabled(false), 0x1b88970, 0x287f018, remove_OnClickAction; depois `<i>` = 0 e yield.
- Estado 1: loop B (click) sobre a mesma lista: por item, PerformRemoteClick; depois `<i>` += 1; se `<i>` < 4 → yield; se `<i>` >= 4 → loop C.
- Loop C (turn-on): por item, 0x24f0700, set_enabled(true), 0x1b88970, 0x287f018, add_OnClickAction; depois return false. **x19 é sobrescrito com o Current neste loop** (o epílogo restaura x19/x20 da pilha).
- Yield: WaitForSeconds(0.5) NOVO a cada yield (fmov s0,#0.5), estado 1, return true. Total 4 yields no caminho normal (1 após loop A + 3 após passes 1–3).
- Enumerador struct: criação 0x2cf12b4 (buffer de retorno em x8, 24 bytes), MoveNext 0x29c0b20, Dispose 0x29c0b1c — **todos não resolvidos** (U4).
- Guardas contados do desassembly: 10 null → 6 entradas de sink 0x1edc644..0x1edc658 (**SEIS** `bl 0x1b88980` consecutivos — recontados; cf. lição do piloto sobre "four" vs seis). **Nenhum** bounds-guard sink (sem 0x1b88988 — ausência explícita, U2).
- Região finally (0x1edc65c..0x1edc7c4): 8 `b` de landing-pad dispatch (0x1edc660..0x1edc67c: 3→0x1edc6e8, 3→0x1edc754, 2→0x1edc680); 4 sub-blocos com o padrão `cmp w1,#1; b.ne` + par 0x3f939e0/0x3f939f0 + Dispose 0x29c0b1c + helper 0x1b88978; saídas de volta ao corpo principal (0x1edc508, 0x1edc5d0, 0x1edc624); o último bloco termina com `bl 0x1c4d150` e `bl 0x1914dc0` **sem ret** no window. Mapeamento de entrada desconhecido (U10).
- Campos da máquina (owner.cs linhas 8–11): `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20, `<i>5__2` +0x28. Fábrica `Blink()` linhas 59–60, privada, sem parâmetros.

## Resolvidos (metadata_targets do próprio censo)

5 alvos distintos, 6 sites: set_enabled 0x3cc79b8 (0x060006d6, mdi 86830) ×2, WaitForSeconds..ctor 0x3cd11cc (0x060007e5, mdi 87101) ×1, remove_OnClickAction 0x22c00f4 (0x06007d09, mdi 32008) ×1, PerformRemoteClick 0x22c07a8 (0x06007d12, mdi 32017) ×1, add_OnClickAction 0x22c0044 (0x06007d08, mdi 32007) ×1.
Não resolvidos: 0x2cf12b4 ×3, 0x29c0b20 ×3, 0x29c0b1c ×9, 0x24f0700 ×2, 0x287f018 ×2, 0x3f939e0 ×3, 0x3f939f0 ×3, 0x1c4d150 ×1, 0x1914dc0 ×1, mais os helpers IL2CPP (0x1b886e8 ×8, 0x1b88970 ×3, 0x1b88694 ×1, 0x1b88980 ×6, 0x1b88978 ×6).

## Divergências

- **D2** (nova): gap do censo na região finally — ver cruzamento acima.

## Unknowns

U1–U11 no result.json. Destaques: U2 (ausência de bounds-guard), U4 (9 alvos não resolvidos), U8 (fábrica/ctor/Dispose/Current/Reset não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (mapeamento de entrada da região finally + saída após 0x1914dc0).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
