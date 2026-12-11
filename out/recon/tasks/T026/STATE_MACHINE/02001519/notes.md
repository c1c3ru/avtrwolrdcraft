# Notas — T026/STATE_MACHINE/02001519 (filho 8/20 do sub-lote 8)

Máquina: `<CastCoroutine>d__16`, typedef 5399, token `0x02001519`,
dono `PWC.Level.LevelCastCameraScreenFilmRollOnDropAreaHandler`. Base: main
HEAD `9491571f`, tasks.json revisão 1919, filho em estado `pending`,
disposição `required_historical_169`, dependências `T022, T023, T024, T025`.
Trabalho local apenas: nenhuma escrita no GitHub, nenhuma alteração na
fila, nenhum clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (25.431 bytes, SHA
     `6f4e0b57aff1841676db553a9532d313223174a1843eafb999fe051f66f17ac4`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (444 bytes, SHA
     `97378405a40804f3c8bd13b7cfc306a1c2b72a244183571f290885673f18ae8a`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (2.525 bytes, SHA
     `bec1597141724f84f68d52cce2ed2e3637826755f6411cd9bb47cd7695e33f37`) —
     arquivo pequeno, com a classe do dono inteira.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `a2661c06ad535a15c00f16b59cd5d006f007dfa7949890aebd8ab7a48fd902c1`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `6ca4d1f6797afb645488a4bcb4fffddf3d7fe4882f40b4405938c6536c30cb25`): **111/111 endereços alcançáveis, 14/14 calls,
   17/17 taken edges idênticos**. Janela `0x2271474..0x2271630`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T11** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Sem dispatch virtual (`BLR`) nesta janela — todas as
     chamadas são `BL` diretos, exceto a desconhecida `0x30e0b10`.
   - Estado 0: `state=-1`; `get_OccupiedSpriteRenderers` sobre
     `_currentFilmRoll` (`+0x40`); guarda o array em `<spriteRenderers>5__2`
     (`+0x28`, com write barrier) e o `Length` em `<length>5__3` (`+0x30`);
     lista nula/vazia → `false`.
   - Estado 1: `state=-1`; `_currentIndex = (_currentIndex+1) %
     <length>` (sdiv/msub medidos); cai no corpo compartilhado.
   - Corpo compartilhado: `_isCasting` (`+0x34`) falso → `false`;
     índice >= `Length` → helper de bounds `0x1b88988` (novo, U12);
     elemento `[array+0x20 + índice*8]`; `get_sprite`, `get_texture`,
     `get_material`; chamada desconhecida `0x30e0b10` (U13) que escreve o
     `ValueTuple<Texture, Material>` em `[sp]`;
     `SetTextureOnCastPreview` com esse tuple.
   - Yield: `<length> != 1` → `WaitForSecondsRealtime(_secondsBetweenPhotos)`
     (campo float do dono em `+0x30`, não literal), `Current` = o objeto,
     `state=1`, `return true`. `<length> == 1` → `false` (um só frame:
     projeta uma vez e completa).
   - Nulls → helper `0x1b88980` (`0x2271628`, penúltima instrução).
4. **Cpp2IL** — `LevelCastCameraScreenFilmRollOnDropAreaHandler.cs`
   (2.525 bytes, SHA `bec15971…`): classe `d__16` nas linhas 6–43 (5
   campos: `<>1__state` `+0x10`, `<>2__current` `+0x18`, `<>4__this`
   `+0x20`, `<spriteRenderers>5__2` `+0x28`, `<length>5__3` `+0x30`);
   `get_Current` com `Length: 8` (linhas 17 e 23, só hint); factory
   `CastCoroutine()` com `[IteratorStateMachine]` (linhas 63–64). Os
   campos do dono usados no MoveNext estão nomeados no mesmo arquivo:
   `_secondsBetweenPhotos` `+0x30`, `_isCasting` `+0x34`, `_currentIndex`
   `+0x38`, `_currentFilmRoll` `+0x40` — U2 resolvido para este filho.
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 111 instr., 444 B, arestas, 14 calls | `census.json` + `.bin` | `6f4e0b57…` / `97378405…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `a2661c06ad535a15c00f16b59cd5d006f007dfa7949890aebd8ab7a48fd902c1` (capstone 5.0.7) |
| Cross-check 111/111, 14/14, 17/17 | `crosscheck.json` | `6ca4d1f6797afb645488a4bcb4fffddf3d7fe4882f40b4405938c6536c30cb25` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `bec15971…` |
| Aceite do filho / escopo do sub-lote 8 | `t026_proposed_tasks.json` | `60d8cd7a…` |
| Formato do contrato (modelo) + helpers 0x1b88980/0x1b88694 | `pilot-results/02000278/result.json` | `3eb4c173…` |

SHAs dos inputs externos fixados (não presentes localmente, não usados):
`libil2cpp.so` `b63661fa…`, `global-metadata.dat` `1ea14cf5…`,
`metadata_methods.jsonl` `7d6a73ce…`. Os outros 4 `input_refs` da fila
também não estão presentes localmente e não foram usados.

## Divergências encontradas

Nenhuma divergência contra evidência prévia: não há contrato anterior para
este filho e o censo bate 100% com o desassembly independente.

## Unknowns explícitos (resumo; detalhe no result.json, U1–U13)

- **U1** — helper `0x1b88980` (todos os null-checks).
- **U2** — resolvido para este filho: campos do dono nomeados no `.cs`;
  layout de array IL2CPP (`+0x18` Length, `+0x20` dados) medido por
  forma de acesso.
- **U3** — semântica do scheduler Unity (yield de WaitForSecondsRealtime,
  parada, destruição do host).
- **U4** — n/a: sem dispatch virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8`, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U10** — valor de `_secondsBetweenPhotos` em runtime (campo, não
  literal).
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b88988` (índice >= Length; 0x8 após o helper de
  null).
- **U13** — identidade da chamada `0x30e0b10` (escreve o ValueTuple em
  `[sp]`).

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera realtime, parada e destruição do host vivem fora deste recorte.
- Diferença digna de nota: o yield aqui é `WaitForSecondsRealtime`
  (realtime, insensível a `Time.timeScale`), não o `WaitForSeconds` do
  irmão 020014a2 — a revisão pode querer conferir a semântica de pausa.
