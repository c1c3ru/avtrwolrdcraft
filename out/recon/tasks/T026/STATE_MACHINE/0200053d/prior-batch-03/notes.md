# Notas — T026/STATE_MACHINE/0200053d (lote 3, sub-lote 13)

Máquina: `<Start>d__3`, typedef 1339, token `0x0200053d`,
dono `MaxDummyStarsPassData.StarsPassDataManager`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa,
   HEAD `d59ef7f3`):
   - `census.json` (8.401 bytes, SHA
     `f2a990a2e625969f0f1005ef1db87371ecd5cf7df38071f633fdf3300456271c`) —
     confere com a spec em `specs_sub-batch-13.json`.
   - `census.bin` (124 bytes, SHA
     `e3fbda1104ce0846d3496c84e37744d1c70e4ff6e4d5173aba871704344d2c1d`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (1.596 bytes, SHA
     `e1cdac711dc052ff3d3204a728474c7e5a91b5498b63831bf5b89461c5ed93b1`) —
     `out/cpp2il/DiffableCs/Assembly-CSharp/MaxDummyStarsPassData/StarsPassDataManager.cs`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`):
   **31/31 endereços alcançáveis, 4/4 calls, 5/5 taken edges idênticos**;
   RET único em `0x1d4eb70` (nomeado separadamente, nunca contado como taken).
   Janela `0x1d4eafc..0x1d4eb78`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Não há jump table nem branch indireto nesta janela.
3. **file_offset re-derivado do próprio censo**: os 2 `metadata_targets`
   deste filho têm ambos `file_offset == vaddr - 0x4000`
   (WaitUntilStoreReady `0x1d4dfd4 -> 0x1d49fd4`, Init `0x1d4bfb0 ->
   0x1d47fb0`). MoveNext `file_offset = 0x1d4aafc`. Cross-check contra o
   `libil2cpp.so` do repo (HEAD `d59ef7f3`, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`):
   o `census.bin` é byte-idêntico ao `.so` nesse `file_offset` — delta
   confirmado de forma independente, não copiado de outro lote.
4. **Dono parseado** (`owner_parsed.json`): classe `<Start>d__3`
   (owner.cs linha 6, 3 campos), 6 stubs, fábrica `Start()`
   (owner.cs linhas 58-59). Campo do dono usado no MoveNext:
   `_starsPassViewManager` +0x28 (linha 48).
5. **Sem lazy-init guard**: este MoveNext NÃO tem verificação de flag nem
   chamada ao helper `0x1b886e8` — verificado no desassembly e no censo
   (mesmo caso do 02000537).

## O contrato (resumo)

- **Estados**: 0 (inicial), 1 (após o yield), -1 (marcador de em-progresso),
  fora-de-faixa (incl. -1 após exceção) → retorna false.
- **Dispatch** (`0x1d4eb0c`): `cmp w8,#1`; `b.eq 0x1d4eb44` (estado 1);
  `cbnz w8 -> 0x1d4eb60` (fora-de-faixa → false); estado 0 cai no corpo.
- **Estado 0**: **único yield**: `Current = WaitUntilStoreReady(1)` —
  enumerator aninhado com **forceRefresh=true** (a fábrica é a do filho
  02000539; o irmão 02000537 chama a mesma fábrica com `x0 = 0`, i.e.
  forceRefresh=false) — próximo estado 1, retorna true (`0x1d4eb18-0x1d4eb40`).
- **Estado 1**: `StarsPassViewManager.Init()` em `_starsPassViewManager`
  (+0x28) e retorna false.
- **Término**: a máquina completa no segundo `MoveNext` no mais tardar
  (estado 1 → Init → false), salvo desvio para o sink.
- **Erro**: 2 sites `cbz` (`<>4__this` nulo, `_starsPassViewManager` nulo)
  → sink `BL 0x1b88980` em `0x1d4eb74` (última instrução da janela); se o
  helper lança ou retorna é desconhecido (U1).
- **Cancelamento**: sem token/flag; `Dispose`/`Current`/`Reset` não medidos
  (só stubs .cs) — U3.

## Divergência encontrada nas specs guardadas

- A spec lista `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
  versioned; user PC/Drive only)". Está DESATUALIZADA: o `.so` está na main
  em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes, como a spec diz.

## Status

**Pending-candidato (accept-partial)** — o recorte MoveNext está completo e
reconciliado (31/31), mas `Dispose`/`Current`/`Reset`/fábrica não foram
medidos, `complete_body_proven=false`, o ciclo de vida do enumerator aninhado
(U5) e o sink helper (U1) não têm semântica provada, e as dependências
T024/T025 estão pendentes. Nada foi marcado done; aguarda revisão independente.
