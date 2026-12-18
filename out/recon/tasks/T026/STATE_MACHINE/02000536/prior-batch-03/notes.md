# Notas — T026/STATE_MACHINE/02000536 (lote 3, sub-lote 13)

Máquina: `<FinalizeInitCoroutine>d__38`, typedef 1332, token `0x02000536`,
dono `StarsPass.StarsPassViewManager`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa,
   HEAD `d59ef7f3`):
   - `census.json` (19.482 bytes, SHA
     `318b3fbb103869e8bf1fdf69131ae2e9bb5551b506f833b791a1a0be689e3ca6`) —
     confere com a spec em `specs_sub-batch-13.json`.
   - `census.bin` (296 bytes, SHA
     `f1c06d00e8aec2f74d605c1019ce761298934c736f46fd0b43bae79d10505249`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (7.286 bytes, SHA
     `639491fc2fd9b777ac03eae58b2ad05a0d18a4ae23781e4cea832f412a4c3639`) —
     `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassViewManager.cs`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`):
   **74/74 endereços alcançáveis, 13/13 calls, 11/11 taken edges idênticos**;
   RET único em `0x1d4df18` (nomeado separadamente, nunca contado como taken).
   Janela `0x1d4ddf8..0x1d4df20`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Não há jump table nem branch indireto nesta janela.
3. **file_offset re-derivado do próprio censo**: os 7 `metadata_targets`
   deste filho têm todos `file_offset == vaddr - 0x4000` (ex.:
   op_Inequality `0x3ccab90 -> 0x3cc6b90`, ForceRebuildLayoutImmediate
   `0x3f14b14 -> 0x3f10b14`, HideLoadingScreen `0x1d4be7c -> 0x1d47e7c`).
   MoveNext `file_offset = 0x1d49df8`. Cross-check contra o `libil2cpp.so` do
   repo (HEAD `d59ef7f3`, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`):
   o `census.bin` é byte-idêntico ao `.so` nesse `file_offset` — delta
   confirmado de forma independente, não copiado de outro lote.
4. **Dono parseado** (`owner_parsed.json`): classe
   `<FinalizeInitCoroutine>d__38` (owner.cs linha 28, 3 campos:
   `<>1__state` +0x10, `<>2__current` +0x18, `<>4__this` +0x20), 6 stubs,
   fábrica `FinalizeInitCoroutine()` (owner.cs linhas 187-188). Campos do dono
   usados no MoveNext: `_starsPassLongBar` +0x28 (linha 113),
   `_mainHorizontalContent` +0x50 (linha 123).

## O contrato (resumo)

- **Estados**: 0 (inicial), 1 (após o yield), -1 (marcador de em-progresso),
  fora-de-faixa (incl. -1 após exceção) → retorna false.
- **Dispatch** (`0x1d4de30`): `cmp w8,#1`; `b.eq 0x1d4de64` (estado 1);
  `cbnz w8 -> 0x1d4df0c` (fora-de-faixa → false); estado 0 cai no corpo.
- **Estado 0**: **único yield**: `Current=null`, próximo estado 1,
  retorna true (`0x1d4de40-0x1d4de60`).
- **Estado 1**: se `_mainHorizontalContent` não é nulo,
  `ForceRebuildLayoutImmediate`; `HideLoadingScreen()`; `Init` da
  `_starsPassLongBar` com o dono; `get_gameObject` + `SetActive(true)` da
  barra; `AutoClaimReachedCurrencyGifts()`; cai no epílogo e retorna false.
- **Término**: a máquina completa no segundo `MoveNext` no mais tardar
  (estado 1 → T4 → false), salvo desvio para o sink.
- **Erro**: 4 sites `cbz` → sink `BL 0x1b88980` em `0x1d4df1c` (última
  instrução da janela); se o helper lança ou retorna é desconhecido (U1).
  O teste de nulidade de `_mainHorizontalContent` (`op_Inequality`, tbz
  `0x1d4dea0`) NÃO desvia para o sink — só pula o `ForceRebuild`.
- **Cancelamento**: sem token/flag; `Dispose`/`Current`/`Reset` não medidos
  (só stubs .cs) — U5.

## Divergência encontrada nas specs guardadas

- A spec lista `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
  versioned; user PC/Drive only)". Está DESATUALIZADA: o `.so` está na main
  em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes, como a spec diz.

## Status

**Pending-candidato (accept-partial)** — o recorte MoveNext está completo e
reconciliado (74/74), mas `Dispose`/`Current`/`Reset`/fábrica não foram
medidos, `complete_body_proven=false`, o sink helper (U1) e os helpers de
guarda (U2–U4) não têm semântica provada, e as dependências T024/T025 estão
pendentes. Nada foi marcado done; aguarda revisão independente.
