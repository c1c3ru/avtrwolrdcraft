# Notas — T026/STATE_MACHINE/02000537 (lote 3, sub-lote 13)

Máquina: `<Start>d__36`, typedef 1333, token `0x02000537`,
dono `StarsPass.StarsPassViewManager`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa,
   HEAD `d59ef7f3`):
   - `census.json` (7.539 bytes, SHA
     `1989ce31a6a61ce7b16fa9381f123fb39fdb5690cf93daf7cb126e9199818bef`) —
     confere com a spec em `specs_sub-batch-13.json`.
   - `census.bin` (104 bytes, SHA
     `981a9a287d2ea34a2bd103fee5f72276232743826cabf1260b0da3e879eeac3f`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (7.286 bytes, SHA
     `639491fc2fd9b777ac03eae58b2ad05a0d18a4ae23781e4cea832f412a4c3639`) —
     `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassViewManager.cs`
     (mesmo arquivo do 02000536).
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`):
   **26/26 endereços alcançáveis, 4/4 calls, 4/4 taken edges idênticos**;
   RET único em `0x1d4dfcc` (nomeado separadamente, nunca contado como taken).
   Janela `0x1d4df6c..0x1d4dfd4`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Não há jump table nem branch indireto nesta janela.
3. **file_offset re-derivado do próprio censo**: os 2 `metadata_targets`
   deste filho têm ambos `file_offset == vaddr - 0x4000`
   (CancelLoadingScreenAutoHide `0x1d4bdf8 -> 0x1d47df8`,
   WaitUntilStoreReady `0x1d4dfd4 -> 0x1d49fd4`). MoveNext
   `file_offset = 0x1d49f6c`. Cross-check contra o `libil2cpp.so` do repo
   (HEAD `d59ef7f3`, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`):
   o `census.bin` é byte-idêntico ao `.so` nesse `file_offset` — delta
   confirmado de forma independente, não copiado de outro lote.
4. **Dono parseado** (`owner_parsed.json`): classe `<Start>d__36`
   (owner.cs linha 66, 3 campos), 6 stubs, fábrica `Start()`
   (owner.cs linhas 234-235).
5. **Sem lazy-init guard**: este MoveNext NÃO tem verificação de flag nem
   chamada ao helper `0x1b886e8` — verificado no desassembly e no censo.
   Difere dos outros filhos do sub-lote, que têm o guard.

## O contrato (resumo)

- **Estados**: 0 (inicial), 1 (após o yield), -1 (marcador de em-progresso),
  fora-de-faixa (incl. -1 após exceção) → retorna false.
- **Dispatch** (`0x1d4df7c`): `cmp w8,#1`; `b.eq 0x1d4dfc0` (estado 1);
  `cbnz w8 -> 0x1d4dfc8` (fora-de-faixa → false); estado 0 cai no corpo.
- **Estado 0**: `CancelLoadingScreenAutoHide()` e **único yield**:
  `Current = WaitUntilStoreReady(0)` (enumerator aninhado), próximo estado 1,
  retorna true (`0x1d4df88-0x1d4dfbc`). O alvo `0x1d4dfd4` é exatamente o
  próximo metadata start — a fábrica `WaitUntilStoreReady` cuja máquina é o
  filho 02000539 (`<WaitUntilStoreReady>d__0`).
- **Estado 1**: `state=-1`, retorna false — o enumerator aninhado completou.
- **Término**: a máquina completa no segundo `MoveNext` no mais tardar
  (estado 1 → false), salvo desvio para o sink.
- **Erro**: 1 site `cbz` (`<>4__this` nulo, `0x1d4df94`) → sink
  `BL 0x1b88980` em `0x1d4dfd0` (última instrução da janela); se o helper
  lança ou retorna é desconhecido (U1).
- **Cancelamento**: sem token/flag; `Dispose`/`Current`/`Reset` não medidos
  (só stubs .cs) — U3.

## Divergência encontrada nas specs guardadas

- A spec lista `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
  versioned; user PC/Drive only)". Está DESATUALIZADA: o `.so` está na main
  em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes, como a spec diz.

## Status

**Pending-candidato (accept-partial)** — o recorte MoveNext está completo e
reconciliado (26/26), mas `Dispose`/`Current`/`Reset`/fábrica não foram
medidos, `complete_body_proven=false`, o parâmetro da fábrica aninhada (U5)
e o sink helper (U1) não têm semântica provada, e as dependências T024/T025
estão pendentes. Nada foi marcado done; aguarda revisão independente.
