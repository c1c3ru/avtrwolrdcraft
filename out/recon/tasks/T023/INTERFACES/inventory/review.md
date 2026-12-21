# Revisão independente — T023/INTERFACES/inventory

- **Veredito proposto:** accept-partial
- **Veredito adjudicado:** **accept-partial** (mantido)
- **Revisor:** independente (Grupo B, Onda A); recontagem própria do dump `.cs`
  com parser e regex próprios (não reutilizado o script do trabalhador).
- **Base:** índice rev 2379; insumos com SHAs re-verificados antes do uso.

## Checks (re-derivados por conta própria)

| # | Check | Resultado |
|---|-------|-----------|
| I1 | Dump: 4.197 arquivos `.cs` | PASS |
| I2 | Kinds: interface 104, enum 142, struct 15; class 3.934 no meu parser + 2 sintéticos não-parseados (`<Module>`, `<PrivateImplementationDetails>`, nomes com `<>` fora da minha regex) = 3.936 | PASS (diferença explicada, não é divergência) |
| I3 | `IHasPersistentData`: **269** implementadores (lista do `interface_implementers.jsonl` re-contada: 269) | PASS — igual a metadata 269 e a `recon_pd_schema.implementers()` 269 |
| I4 | `IRequirePDSceneObject`: meu parser (todos os kinds) dá **276**; trabalhador (só class/struct) dá 275. A diferença é exatamente 1: a própria `IHasPersistentData`, que estende `IRequirePDSceneObject` (`IHasPersistentData.cs`, linha 3). Metadata = 276 | PASS — a explicação do trabalhador (275 vs 276) é confirmada pelos dois lados |
| I5 | `ILevelSpawnDuringGameplay`: 69 | PASS |
| I6 | Arestas/tipos com a regra class/struct do trabalhador: meus 949 arestas / 482 tipos / 86 distintas / 18 zero-implementer, menos as 14 arestas interface→interface (13 interfaces que estendem interfaces) = **935 / 469 / 83 / 21** exatos. As 3 interfaces "zero" a mais do trabalhador (`IEditor_LevelPDPrefabDiagnosticsTest`, `IEditor_LevelSceneElementDiagnosticsTest`, `ITestAssetSpineRequirementBase`) são estendidas só por outras interfaces | PASS — contagens reproduzidas exatamente sob a regra de escopo declarada |
| I7 | `LevelItem.cs`: base list com `DragDropItemBase` + 8 interfaces, mesma ordem do metadata; metadata `interfacesCount` = 8 (typedef 5880, parse próprio) | PASS (8/8) |
| I8 | Metadata (parse próprio): seção `interfaces` 6.404 refs; `interfaceOffsets` 18.868 linhas | PASS |
| I9 | Derivação de `interfaceOffsets` só do `.cs` segue unknown; nenhum dispatch presumido por nome | PASS |
| I10 | Dicionário Grupo A: 10.829 linhas re-contadas; contagens de reconciliação (11.413 / 4.197) citadas consistentemente | PASS (citação) |

## Divergência T024 registrada (sem alterar o trabalho do T024)

Lido em disco:

- `t024-onda-b/work/T024__INTERFACES__dispatch/result.json`,
  `counts.interface_joined` = **13.361** (valor da Onda B, superado).
- `t024-onda-b/fixups/INTERFACES/result.json`,
  `counts.interface_joined` = **13.423** (pós-fix-up, +62).

**Valor correto a citar: 13.423** (pós-fix-up, o estado atual do T024).
13.361 só vale como "valor do `result.json` da Onda B". O trabalhador já cita
ambos; nenhuma correção no trabalho do T024.

## Defeitos

Nenhum defeito material.

## Fix-ups prescritos

- **F-IF-1 (citação):** nas citações ao T024, usar **13.423** como valor corrente
  de `interface_joined`, qualificando 13.361 como o valor superado da Onda B.

## Motivo do veredito

Inventário reproduzido exatamente sob a regra de escopo declarada
(class/struct only); cross-checks triplos de `IHasPersistentData` (269 = 269 = 269)
e a explicação do 275 vs 276 confirmadas por recontagem independente nos dois
lados; `LevelItem` 8/8; `interfaceOffsets` corretamente unknown a partir do `.cs`.
Parcial pelos resíduos R-IF-1 (derivação unknown) e R-IF-2 (aninhados não contados).
