# Notas — 02000a1e `<GetAllAnimals>d__39` (LevelReactionOfAnimalsOnCAAnimationHandler) — 2026-12-11

Sub-lote 4, filho 15 de 20. Base: main HEAD 9491571f, tasks.json revisão 1919.

## Evidência (verificada)

- Spec: `t026_proposed_tasks.json` batch 4, type_definition_index 2588, census SHA `500392086fb4994d98099901f733a79255cad581870e0b798b3990093b77d58c`, 128 reachable.
- Census `.json`: `out/recon/t026-flow-census/02000a1e.json`, SHA verificado contra a spec: `500392086fb4994d98099901f733a79255cad581870e0b798b3990093b77d58c`.
- Census `.bin`: `out/recon/t026-flow-census/02000a1e.bin`, SHA `d0a5f64946b8f82dcc23d58e7c79bb092c52b83831d7012b3a5aa175f9ed3b68`, igual ao `inspection.sha256` do census (528 bytes).
- Owner `.cs`: `out/cpp2il/DiffableCs/Assembly-CSharp/Game/Level/LevelReactionOfAnimalsOnCAAnimationHandler.cs`, SHA `4fa6e683e85ced48b0726c14eddd120b310d4d579045b785906addeda686fef1` (7.415 bytes).
- Desassembly independente (capstone 5.0.7, sistema — não é código do repo): `move-next.asm.txt`, SHA `e3a7277678af3aacaae7e037534087faccb67f0825e6c0257aba083f3d3d1a2a`, janela 0x1ee4e20..0x1ee5030 (528 bytes), 132 instruções.

## Cruzamento censo × desassembly — DIVERGÊNCIA D2 (pequena)

- Endereços alcançáveis: censo 128/128 presentes no desassembly, mas o window tem 132 instruções — **4 instruções fora do conjunto alcançável**: os landing pads 0x1ee4fac, 0x1ee4fb0, 0x1ee4fb4, 0x1ee4fb8 (cada um `b #0x1ee4fbc`). O censo inclui o primeiro pad (0x1ee4fa8), mas não os outros quatro.
- Calls: censo 20/20 = window 20/20 (todos BL, 0 BLR) — **sem gap de calls**.
- Taken edges: censo 17/17 + 1 RET presentes; window tem 21 taken + 1 RET — 4 edges a mais (os quatro pads → 0x1ee4fbc).
- Mesmo tipo de D2 do 02000a00 (região exception/finally, `exception_edges_recovered=false`), menor extensão aqui. O array `calls` do result.json é a lista full-window (idêntica à do censo neste filho).

## Medido

- 2 estados (0, 1) + terminal. A máquina implementa **IEnumerable<LevelAnimal> + IEnumerator<LevelAnimal>**; a fábrica retorna `IEnumerable<LevelAnimal>` — consumo via foreach, não necessariamente via StartCoroutine.
- Estado 0: state=-1; cria enumerador struct (0x2cf12b4) sobre uma lista estática ([x0,#0xb8]→[x8,#0x30], identidade não resolvida) e o armazena **na máquina** em `<>7__wrap1` (+0x28..+0x38, `Enumerator<LevelItem>`, owner.cs linha 71); cai no loop try.
- Estado 1: state=**-3** (marcador de região try — medido: `mov w8,#-3` em 0x1ee4f0c); loop: MoveNext do enumerador (0x29c0b20); falso → `<>m__Finally1`, limpa `<>7__wrap1`, return false. Por item: pula nulls; filtro de tipo (rank + tabela de interfaces) contra o tipo GOT 0x41ad000+0x2c8 (identidade não resolvida); match → Current = item (LevelAnimal tipado), estado 1, return true. Um item por MoveNext.
- Região finally (0x1ee4fa4..0x1ee502c): sink null (1 guarda: cbz x0 em 0x1ee4ec8) → 5 landing pads `b #0x1ee4fbc` (0x1ee4fa8..0x1ee4fb8 — **cinco**, recontados); padrão `cmp w1,#1` + par 0x3f939e0/0x3f939f0 + dispose 0x1915830 + helper 0x1b88978; dispatch: se estado é 1 **ou -3** → `<>m__Finally1` (0x1ee5020); termina com `bl 0x1914dc0` **sem ret** no window.
- **`<m__Finally1` resolvido:** vaddr 0x1ee5030 (o next_metadata_start do window; corpo NÃO está neste window), token 0x06003a2b, mdi 14890 — resolvido pelos metadata_targets do próprio censo (2 sites). É o único alvo não-helper resolvido neste filho.
- Guardas: 1 null → 0x1ee4fa4 (bl 0x1b88980). **Nenhum** bounds-guard sink (sem 0x1b88988 — ausência explícita, U2).
- Campos da máquina (owner.cs linhas 68–71): `<>1__state` +0x10, `<>2__current` +0x18 (LevelAnimal tipado), `<>l__initialThreadId` +0x20, `<>7__wrap1` +0x28. Fábrica `GetAllAnimals()` linhas 171–172, privada, retorna IEnumerable<LevelAnimal>.
- Detalhe: o ponteiro da máquina é salvo em [sp,#0x48] (x19 é reusado para tipos GOT); [sp,#0x40] guarda o endereço desse slot — handle da maquinaria de exceção/finally.

## Resolvidos (metadata_targets do próprio censo)

1 alvo, 2 sites: `<>m__Finally1` 0x1ee5030 (token 0x06003a2b, mdi 14890).
Não resolvidos: 0x2cf12b4 ×1, 0x29c0b20 ×1, 0x3f939e0 ×1, 0x3f939f0 ×1, 0x1915830 ×1, 0x1c4d150 ×1, 0x1914dc0 ×1, mais os helpers IL2CPP (0x1b886e8 ×5, 0x1b8885c ×1, 0x1b88694 ×2, 0x1b88980 ×1, 0x1b88978 ×2). Lista-fonte e tipo-alvo do filtro também não resolvidos por nome.

## Divergências

- **D2** (pequena): 4 landing pads fora do conjunto alcançável do censo — ver cruzamento acima.

## Unknowns

U1–U11 no result.json. Destaques: U2 (ausência de bounds-guard), U4 (7 alvos não resolvidos + lista-fonte e tipo-alvo sem nome), U8 (fábrica/ctor/Dispose/Current/Reset/GetEnumerator não medidos — Dispose **não** é reivindicado como RET único), U9 (T022–T025), U10 (mapeamento de entrada dos 5 landing pads + corpo de `<>m__Finally1` + saída após 0x1914dc0).

## Arquivos

- `result.json`, `notes.md` (este), `claim.json`, `move-next.asm.txt`, `census.json`, `movenext.bin`, `owner.cs`, `analysis.txt`, `child.json`.
- SHAs fixos: native `b63661fa…`, metadata `1ea14cf5…`, metadata_methods.jsonl `7d6a73ce…` (todos 404 na main).
