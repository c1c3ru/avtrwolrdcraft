# T023/INTERFACES/inventory — notes

## Veredito proposto: accept-partial

Inventário completo de interfaces por tipo a partir do DiffableCs
(4.197/4.197 arquivos Assembly-CSharp, 0 faltando): 104 interfaces
declaradas, 469 tipos implementando ao menos uma, 935 arestas, 83
interfaces distintas implementadas. `IHasPersistentData`: 269
implementadores — igual ao metadata e igual à ferramenta original.
Derivação de `interfaceOffsets` a partir só do `.cs` segue unknown;
nenhum dispatch presumido por nome. Nada marcado done.

## Método

1. Árvore `out/` enumerada via API git/trees no subtree `out/`
   (SHA `787e8bdf…`, completa, não truncada — a árvore recursiva da raiz
   trunca e não lista `out/`): **11.413 `.cs` no DiffableCs, 4.197 em
   Assembly-CSharp**. (O teste inicial de `LevelMakerSwitcher.cs` no
   caminho plano deu 404 porque o caminho real é
   `PWC/Level/LevelMakerSwitcher.cs` — a enumeração resolveu isso.)
2. Download dos 4.197 `.cs` via `raw.githubusercontent.com`, sequencial,
   pausa de 0,35 s, resume-safe. Primeira passada: 20 FAILs por timeout
   (índices 3657–3676, `PazuCore/Analytics/Internal/*`); resume buscou
   os 20 com 0 falhas. Final: 4.197/4.197, 0 faltando.
   (O downloader morreu uma vez junto com a sessão que o lançou; foi
   relançado como sessão rastreada e completou.)
3. Inventário por `run_inventory.py` próprio: regex `TYPE` e regra de
   tipos de topo (indent zero) de `tools/recon_pd_schema.py`,
   generalizada para todas as interfaces; base lists divididas só por
   vírgulas de topo (respeita `<>`).
4. Cross-checks: `recon_pd_schema.implementers()` para
   `IHasPersistentData`; inventário de interfaces a partir do metadata
   local (`interfaces` 6.404 refs, `interfaceOffsets` 18.868 linhas);
   declaração do `LevelItem.cs` vs metadata.

## Provas

### Inventário DiffableCs (Assembly-CSharp)

- 4.197 arquivos, 4.197 tipos de topo (1 por arquivo), 0 não-parseados.
- Kinds: class 3.936, enum 142, struct 15, interface **104**.
- Tipos com alguma base list: 3.241; arestas de base list
  (class/struct): 4.718.
- Tipos implementando ≥1 interface declarada em Assembly-CSharp: **469**;
  arestas implementador: **935**; interfaces distintas implementadas: **83**.
- Top: `IRequirePDSceneObject` 275, `IHasPersistentData` 269,
  `ILevelSpawnDuringGameplay` 69, `IMultiplayer_NetworkIdentityBase` 31.
- 21 interfaces declaradas sem implementadores em Assembly-CSharp
  (lista em `result.json` — maioria `IEditor_*` e `ITestAsset*`,
  interfaces de editor/teste sem implementadores no assembly enviado).

### Cross-checks (todos passam)

- `IHasPersistentData`: DiffableCs **269** = metadata **269** =
  `recon_pd_schema.implementers()` **269** (listas iguais).
- `IRequirePDSceneObject`: DiffableCs 275 vs metadata 276 — diferença
  explicada: a própria interface `IHasPersistentData` estende
  `IRequirePDSceneObject` (`IHasPersistentData.cs`, linha 3); o metadata
  conta a interface como declarante, o inventário `.cs` conta só
  implementadores class/struct.
- `LevelItem`: declaração do `.cs` tem as mesmas 8 interfaces do
  metadata, na mesma ordem
  (`DragDropItemBase` + `ILevelEntity`, `IHasPersistentData`,
  `IRequirePDSceneObject`, `IHasMovableLightSystemObject`,
  `ILevelSpawnDuringGameplay`, `IInteractableItem`,
  `IMultiplayer_NetworkIdentityBase`, `IMultiplayer_PrepareForDrag`).
- Metadata (todas as 96 imagens): 3.033 tipos com ≥1 interface
  declarada, 6.404 refs, 1.284 interfaces distintas; 6.780 tipos com
  `interfaceOffsets`, 18.868 refs — igual às 18.868 linhas do
  `interface_offsets.jsonl` do censo do T024. 21 índices de types-array
  sem resolução de nome (23 ocorrências) — resíduo pequeno, listado.
- T024 (referência, não duplicação): `interfaceOffsets` 18.868 linhas,
  `vtable_slots` 221.020, 16.859 tipos; dispatch por site com 19.447
  sites de interface e 13.423 joins (valor corrente pós-fix-up da Onda B
  do T024, +62 sobre os 13.361 do `result.json` da Onda B). O trabalho
  deste filho é o inventário por tipo a partir do `.cs`; o join por site
  é do T024.

## Escopo e limites

- Só tipos de topo (mesma regra do `implementers()` original). Tipos
  aninhados (ex.: state machines de iterador implementando interfaces
  de framework) não entram na contagem de implementadores.
- Arestas contam só interfaces **declaradas em Assembly-CSharp** (104).
  Interfaces de framework nas base lists (`IDisposable`,
  `IEnumerable`, …) entram nas 4.718 arestas de base list, mas não são
  resolvidas a implementadores aqui; o inventário por metadata cobre
  essas (1.284 distintas, todas as imagens).
- Herança interface→interface não conta como implementação.
- `interfaceOffsets` não é derivável do `.cs` sozinho (precisa do
  metadata); os offsets resolvidos são os do censo do T024.

## Arquivos

- `result.json` — veredito, contagens, evidências, unknowns.
- `final/inventory.json`, `final/interfaces_per_type.jsonl`,
  `final/interface_implementers.jsonl`,
  `final/interfaces_declared.json`, `final/cross_checks.json`.
- `dump/` — os 4.197 `.cs` baixados (evidência).
- `run_inventory.py`, `run_final.py` — scripts próprios.
- `interfaces_meta_summary.json`, `interfaces_meta_per_type.json`
  (em `t023-onda-a/work/`) — inventário por metadata.

## Resíduos

- R-IF-1: derivação de `interfaceOffsets` do `.cs` segue unknown.
- R-IF-2: implementadores aninhados não contados (gap não quantificado).
- R-IF-3: cross-check com o dicionário do Grupo A pendente.

## Próximos passos

Ver `result.json` (`next_steps`).

## Cross-check com o dicionário do Grupo A (feito 2026-12-20)

Contagens de reconciliação conferem exatamente: DiffableCs 11.413 blobs,
19.377.262 bytes, Assembly-CSharp 4.197 arquivos. O dicionário é de field
offsets, não de interfaces — sem sobreposição por interface para checar;
`LevelItem` tem 0 linhas nele (arquivo não verificado lá).
