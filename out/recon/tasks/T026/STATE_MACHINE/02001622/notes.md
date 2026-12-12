# Notas — T026/STATE_MACHINE/02001622 (filho 13/20 do sub-lote 8)

Máquina: `<StartToggling>d__18`, typedef 5664, token `0x02001622`,
dono `PWC.Level.LevelToggleableSpriteOverTime`. Base: main HEAD `9491571f`,
tasks.json revisão 1919, filho em estado `pending`, disposição
`required_historical_169`, dependências `T022, T023, T024, T025`. Trabalho
local apenas: nenhuma escrita no GitHub, nenhuma alteração na fila, nenhum
clone, nenhum script do repo executado.

## O que foi medido (nesta rodada)

1. **Evidência baixada e verificada por SHA** (um download por vez, com pausa):
   - `census.json` (23.078 bytes, SHA
     `074919d87bfd5d4f48f7b09b97d6194ac9e0077919b7fdc4aa09b7e93c8b48ea`) —
     confere com a spec em `t026_proposed_tasks.json` (batch 8).
   - `census.bin` (384 bytes, SHA
     `f79f9f8a0147cf6380406f2846a78a5dfe72bc150ee4f56c28828e8a75774af7`) —
     confere com `inspection.sha256` do censo.
   - `owner.cs` (4.312 bytes, SHA
     `10ab1cd746389a39a2e16055b500547f96f0d11ea6109c045539212bc8588403`) —
     mesmo arquivo do irmão `02001623`.
2. **Desassembly independente de MoveNext** — capstone 5.0.7, salvo em
   `move-next.asm.txt` (SHA
   `675d3ef23987c613ef7ad66d46370ab6ed0e1922f51c1f0b8bd9ba59905339a5`). Cruzamento com o censo (ver `crosscheck.json`,
   SHA `c31bcd07b69366c2114673fe2c2409be3d08a42a5b5576d353b5db1675f5be3e`): **96/96 endereços alcançáveis, 14/14 calls,
   12/12 taken edges idênticos**. Janela `0x22c1cc0..0x22c1e40`, status
   `bounded_flow_only`, `complete_body_proven=false`,
   `exception_edges_recovered=false`.
3. **Tabela de transições T0–T9** construída sobre esse desassembly:
   - Dois estados (0, 1): despacho `cmp #1` → estado 1, resto (exceto 0)
     → `false`. Sem dispatch virtual (`BLR`).
   - Estado 0: `state=-1`; se `_onSoundName` é null/vazio
     (`String.IsNullOrEmpty`), pula direto para o corpo de conclusão —
     sem espera. Senão: `set_sprite(_sprites[0])`, `SoundManager.Play`
     (`_onSoundName`, 1.0, 1.0, 0, 0, 0, 0, 0), `WaitForSeconds(
     GetSoundLength(_onSoundName))` → yield, `state=1`.
   - Estado 1: `state=-1`; `SoundLoopSetActive(true)` +
     `StartCoroutine` (overload de string, `0x3ccbde8` — diferente do
     `StartCoroutine(IEnumerator)` do piloto) → `return false`.
     A máquina completa aqui; o toggle em si corre na coroutine iniciada.
   - Array `_sprites` vazio (`Length == 0`) → helper `0x1b88988`
     (`0x22c1e3c`, última instrução) — checagem do compilador antes do
     acesso a `_sprites[0]`; nulls → helper `0x1b88980` (`0x22c1e38`).
   - `state=1` é guardado por `stur [x19,#-8]` após o `str` pré-indexado
     (`x19` avançou `+0x18`, logo `[x19,#-8] == [this,#0x10]`).
4. **Cpp2IL** — `LevelToggleableSpriteOverTime.cs` (4.312 bytes, SHA
   `10ab1cd7…`): classe `d__18` nas linhas 6–41 (3 campos: `<>1__state`
   `+0x10`, `<>2__current` `+0x18`, `<>4__this` `+0x20`); `get_Current`
   com `Length: 8` (linhas 15 e 21, só hint); factory `StartToggling()`
   com `[IteratorStateMachine]` (linhas 142–143). Campos do dono usados,
   todos nomeados: `_spriteRenderer` `+0x20`, `_onSoundName` `+0x38`,
   `_sprites` `+0x50`. O mesmo arquivo nomeia `SoundLoopSetActive`
   (linha 140) e a factory `ToggleSprites()` (linhas 147–148, máquina
   `d__23` = filho `02001623`).
5. **Sem contrato prévio** — este filho não tem contrato de produtor anterior
   para reconciliar. O censo foi reconciliado instrução por instrução contra
   o desassembly independente; offsets Cpp2IL == acessos do desassembly.
   Factory/ctor/Dispose/Current/Reset são registrados como **não medidos**
   (só assinaturas no `.cs`), não assumidos a partir do piloto.

## De onde veio cada afirmação (arquivo + SHA)

| Afirmação | Fonte | SHA |
|---|---|---|
| MoveNext: 96 instr., 384 B, arestas, 14 calls | `census.json` + `.bin` | `074919d8…` / `f79f9f8a…` |
| Desassembly MoveNext (esta rodada) | `move-next.asm.txt` | `675d3ef23987c613ef7ad66d46370ab6ed0e1922f51c1f0b8bd9ba59905339a5` (capstone 5.0.7) |
| Cross-check 96/96, 14/14, 12/12 | `crosscheck.json` | `c31bcd07b69366c2114673fe2c2409be3d08a42a5b5576d353b5db1675f5be3e` |
| Classe/campos/factory Cpp2IL | `owner.cs` | `10ab1cd7…` |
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
- **U2** — nome do campo estático do singleton `SoundManager` (`[type,
  #0xb8]`) e identidade do objeto em `GOT 0x41d8000+0x6c8`; campos do
  dono nomeados no `.cs`.
- **U3** — semântica do scheduler Unity (yield de `WaitForSeconds`,
  parada, destruição do host).
- **U4** — corpo de `SoundLoopSetActive` (sem bytes locais); sem dispatch
  virtual nesta janela.
- **U5** — regiões completas de exceção e corpos completos.
- **U6** — internos dos helpers de runtime (`0x1b886e8` ×3, `0x1b88694`,
  `0x1b88970`).
- **U7** — StopCoroutine / destruição do host / cancelamento (Dispose não
  medido).
- **U8** — factory/ctor/Dispose/Reset/get_Current além das assinaturas do
  `.cs`; quem inicia esta coroutine é desconhecido.
- **U9 — dependências T022/T023/T024/T025**: T024 sem reconciliação e T025
  parcial (blockers do aceite do pai); T022/T023 não examinados.
- **U11** — cobertura global: este contrato cobre exatamente 1 das 449
  máquinas.
- **U12** — helper `0x1b88988` (array `_sprites` vazio); mapeamento de
  parâmetros do `SoundManager.Play` (8 registradores para
  `parameter_count` 7 — par `(s0,s1)` como um struct é inferência).
- **U13** — a string passada ao `StartCoroutine` não foi lida; o link
  para o filho `02001623` (`ToggleSprites`) é inferência forte, não
  chamada certificada.

## Ressalvas para a revisão

- Não há contrato anterior nem revisão independente registrada para este
  filho. As adições desta rodada **ainda não passaram por revisão
  independente** — o done deste filho depende dela.
- A função de início sozinha **não** certifica a coroutine: agendamento,
  espera, parada e destruição do host vivem fora deste recorte.
- Detalhe digno de nota: o `StartCoroutine` aqui é o overload de string
  (`0x3ccbde8`, token `0x0600075a`) — **não** confundir com o
  `StartCoroutine(IEnumerator)` do piloto (`0x3cd5a48`, token
  `0x06000891`).
