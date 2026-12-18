# Notas — T026/STATE_MACHINE/0200051d (lote 3, sub-lote 13)

Máquina: `<SpawnStarsAndMoveToRandomPositions>d__5`, typedef 1307, token `0x0200051d`,
dono `StarsPass.StarsAnimationUtils`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa,
   HEAD `d59ef7f3`):
   - `census.json` (40.880 bytes, SHA
     `9f4b979e53df638790230179e246f8afeb72763ffc2eb459be01232bde8e1534`) —
     confere com a spec em `specs_sub-batch-13.json`.
   - `census.bin` (800 bytes, SHA
     `ca43eb11d662463d84a9539eeb4ea7fb9295237527d2bd748a9b1b638be1fc6f`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (5.522 bytes, SHA
     `6d8ecdb77886cb6f7bf1307f60c14dd7cd69215662ccba1890dfb15841104c5c`) —
     `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsAnimationUtils.cs`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`):
   **200/200 endereços alcançáveis, 25/25 calls (23 BL + 2 BLR), 20/20 taken edges
   idênticos**; RET único em `0x1d45130` (nomeado separadamente, nunca contado
   como taken). Janela `0x1d44e18..0x1d45138`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Não há jump table nem branch indireto nesta janela (os 2 BLR são invokes de
   delegate com alvo em registrador, contados como calls, não como controle
   desconhecido).
3. **file_offset re-derivado do próprio censo**: os 5 `metadata_targets`
   deste filho têm todos `file_offset == vaddr - 0x4000` (ex.:
   FindValidRandomPosition `0x1d44298 -> 0x1d40298`, LeanTween.move
   `0x1c77ef4 -> 0x1c73ef4`, WaitForSeconds..ctor `0x3cd11cc -> 0x3ccd1cc`).
   MoveNext `file_offset = 0x1d40e18`. Cross-check contra o `libil2cpp.so` do
   repo (HEAD `d59ef7f3`, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`):
   o `census.bin` é byte-idêntico ao `.so` nesse `file_offset` — delta
   confirmado de forma independente, não copiado de outro lote. O segmento
   ELF PT_LOAD RX (`vaddr 0x1914d6c - file offset 0x1910d6c = 0x4000`)
   confirma o delta uma segunda vez.
4. **Constantes float lidas do .rodata do .so (somente leitura)**:
   - `0xb30110` = 0.3 → duração do `LeanTween.move` = `INITIAL_MOVEMENT_DURATION`
     (owner.cs linha 139). Confirma o endereçamento `adrp` do capstone.
   - `0xb30018` = 0.4 → `WaitForSeconds(0.4)` do yield de saída do loop
     (literal; nenhuma constante nomeada em owner.cs vale 0.4).
   - `0xb2ff08` = 0.02 → `WaitForSeconds(0.02)` do yield por estrela
     (literal; `DURATION_BETWEEN_STARS` é 0.05, owner.cs linha 142, e NÃO é
     o valor usado aqui). As três estão no segmento R (delta 0), não no RX.
5. **Dono parseado** (`owner_parsed.json`): classe
   `<SpawnStarsAndMoveToRandomPositions>d__5` (owner.cs linha 93, 11 campos),
   6 stubs, fábrica `SpawnStarsAndMoveToRandomPositions()` (owner.cs linhas
   151-152).

## O contrato (resumo)

- **Estados**: 0 (inicial), 1 (após o yield por estrela), 2 (após o yield de
  saída do loop), -1 (marcador de em-progresso), fora-de-faixa (incl. -1 após
  exceção) → retorna false.
- **Dispatch** (`0x1d44e88`): `cmp w8,#2`; `b.eq 0x1d44eec` (estado 2);
  `cmp w8,#1`; `b.eq 0x1d44f14` (estado 1); `cbnz w8 -> 0x1d44f0c`
  (fora-de-faixa → false); estado 0 cai no corpo.
- **Estado 0**: aloca a `List<Vector3>` de posições finais (`BL 0x1b88970` +
  `BL 0x2d49ce8`, U5/U6), `<i>5__3 = 0`, entra no loop.
- **Loop**: enquanto `<i> < spawnedStarsAmount`: invoca `acquireStar`
  (BLR, U8) com `spawnPosition`, calcula a posição válida com
  `FindValidRandomPosition`, adiciona à lista (inline, com grow path U7),
  anima com `LeanTween.move` (0.3s) + `setEase(2)`, adiciona a estrela a
  `spawnedStars` (inline, grow path U7) e **yield** `WaitForSeconds(0.02)`,
  próximo estado 1.
- **Saída do loop**: **yield** `WaitForSeconds(0.4)`, próximo estado 2.
- **Estado 2**: invoca `onEndAction` (BLR, U8) se não nulo e retorna false.
- **Término**: a máquina completa no MoveNext após o wait de 0.4s
  (estado 2 → false), salvo desvio para o sink.
- **Erro**: 6 sites `cbz` → sink `BL 0x1b88980` em `0x1d45134` (última
  instrução da janela); se o helper lança ou retorna é desconhecido (U1).
- **Cancelamento**: sem token/flag; `Dispose`/`Current`/`Reset` não medidos
  (só stubs .cs) — U9.

## Divergência encontrada nas specs guardadas

- A spec lista `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
  versioned; user PC/Drive only)". Está DESATUALIZADA: o `.so` está na main
  em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes, como a spec diz.

## Status

**Pending-candidato (accept-partial)** — o recorte MoveNext está completo e
reconciliado (200/200), mas `Dispose`/`Current`/`Reset`/fábrica não foram
medidos, `complete_body_proven=false`, os invokes de delegate (U8), os
helpers de alocação/crescimento (U5–U7) e o sink (U1) não têm semântica
provada, e as dependências T024/T025 estão pendentes. Nada foi marcado done;
aguarda revisão independente.
