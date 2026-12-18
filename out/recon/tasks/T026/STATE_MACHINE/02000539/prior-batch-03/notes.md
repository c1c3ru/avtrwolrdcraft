# Notas — T026/STATE_MACHINE/02000539 (lote 3, sub-lote 13)

Máquina: `<WaitUntilStoreReady>d__0`, typedef 1335, token `0x02000539`,
dono `StarsPass.StarsPassStoreReady`. Base: fila revisão 2210, main HEAD `d59ef7f3`, filho em
estado `pending`, disposição `unresolved_scope_pending`, dependências
`T022, T023, T024, T025`. Trabalho local apenas: nenhuma escrita no GitHub,
nenhuma alteração na fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa,
   HEAD `d59ef7f3`):
   - `census.json` (30.828 bytes, SHA
     `b03c8ad20a4e41ab914f3d591766f76e7f7e4fd8c6b8390c793519a47368da0d`) —
     confere com a spec em `specs_sub-batch-13.json`.
   - `census.bin` (556 bytes, SHA
     `2ed845645ed0a750adf777b882ebe5bfa41f6cf6ae0aa49d69351ca93917c332`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (1.244 bytes, SHA
     `f70e76d7f6d4db3556fe7ec2b2337d36dceb3bc3708b45f0ac4f9c0280b03ae1`) —
     `out/cpp2il/DiffableCs/Assembly-CSharp/StarsPass/StarsPassStoreReady.cs`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt`. Cruzamento com o censo (ver `crosscheck.json`):
   **139/139 endereços alcançáveis, 16/16 calls, 25/25 taken edges idênticos**;
   RET único em `0x1d4e2d0` (nomeado separadamente, nunca contado como taken).
   Janela `0x1d4e0ac..0x1d4e2d8`, status `bounded_flow_only`,
   `complete_body_proven=false`, `exception_edges_recovered=false`.
   Não há jump table nem branch indireto nesta janela.
3. **file_offset re-derivado do próprio censo**: os 6 `metadata_targets`
   deste filho têm todos `file_offset == vaddr - 0x4000` (ex.:
   get_IsEditor `0x1ca6610 -> 0x1ca2610`, InvalidateCurrentData
   `0x1d76830 -> 0x1d72830`, IsDataReady `0x1d6f444 -> 0x1d6b444`).
   MoveNext `file_offset = 0x1d4a0ac`. Cross-check contra o `libil2cpp.so` do
   repo (HEAD `d59ef7f3`, SHA
   `b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`):
   o `census.bin` é byte-idêntico ao `.so` nesse `file_offset` — delta
   confirmado de forma independente, não copiado de outro lote.
4. **Dono parseado** (`owner_parsed.json`): classe
   `<WaitUntilStoreReady>d__0` (owner.cs linha 6, 3 campos:
   `<>1__state` +0x10, `<>2__current` +0x18, `forceRefresh` bool +0x20),
   6 stubs, fábrica `WaitUntilStoreReady(bool forceRefresh = false)`
   (owner.cs linhas 44-45). Isso resolve o parâmetro que o filho 02000537
   passa como `x0 = 0` (forceRefresh=false).

## O contrato (resumo)

- **Estados**: 0 (inicial), 1 (espera do singleton), 2 (espera dos dados),
  -1 (marcador de em-progresso), fora-de-faixa (incl. -1 após exceção) →
  retorna false.
- **Dispatch** (`0x1d4e0d8`): `cmp w8,#2` → estado 2 (bloco C);
  `cmp w8,#1` → estado 1 (bloco A); `cbnz` → false; estado 0 cai no corpo.
- **Estado 0**: `get_IsEditor`; se editor → bloco A; se não editor → bloco B.
- **Bloco A (espera do singleton)**: carrega o singleton `StoreManager`
  pela cadeia estática (GOT `0x41af000+0x3c8` → `[type]` → `[+0xb8]` →
  `[+0x18]`, campo estático exato NÃO pinado — U5); `op_Equality(instance,
  null)`: se o singleton é nulo → **yield null**, próximo estado 1; se
  existe → bloco B.
- **Bloco B**: se `forceRefresh` e a flag `[instance,#0x40]` está limpa,
  `InvalidateCurrentData()` (U6); `IsDataReady()` → se pronto, retorna false;
  se não pronto e a flag `[instance,#0x40]` está limpa, `GetStoreData()` →
  bloco C.
- **Bloco C**: `IsDataReady()` → se pronto, retorna false; se não pronto →
  **yield null**, próximo estado 2 (o estado 2 volta direto ao bloco C,
  pulando invalidate e `GetStoreData`).
- **Término**: completa assim que `IsDataReady()` retorna true; sem limite
  provado de yields (depende do backend da loja, U10).
- **Erro**: 4 sites `cbz` (singleton nulo ao carregar) → sink
  `BL 0x1b88980` em `0x1d4e2d4` (última instrução da janela); se o helper
  lança ou retorna é desconhecido (U1).
- **Cancelamento**: sem token/flag; `Dispose`/`Current`/`Reset` não medidos
  (só stubs .cs) — U7.

## Divergência encontrada nas specs guardadas

- A spec lista `out/recon/il2cpp/libil2cpp.so` como "404 on main (not
  versioned; user PC/Drive only)". Está DESATUALIZADA: o `.so` está na main
  em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). `global-metadata.dat` e
  `metadata_methods.jsonl` continuam ausentes, como a spec diz.

## Status

**Pending-candidato (accept-partial)** — o recorte MoveNext está completo e
reconciliado (139/139), mas `Dispose`/`Current`/`Reset`/fábrica não foram
medidos, `complete_body_proven=false`, a identidade do campo estático do
singleton (U5) e da flag `[instance,#0x40]` (U6) não estão provadas, o sink
(U1) não tem semântica provada, e as dependências T024/T025 estão pendentes.
Nada foi marcado done; aguarda revisão independente.
