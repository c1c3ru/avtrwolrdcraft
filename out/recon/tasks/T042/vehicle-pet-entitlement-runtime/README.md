# T042 — entitlement e fluxo de CarMaker/PetMaker

Gerado em 2026-11-14 a partir do `libil2cpp.so` e metadata locais do APK, enumerações Cpp2IL e cruzamentos serializados já preservados no checkout. Reproduzir com:

```sh
tools/venv/bin/python out/recon/tasks/T042/recon_world_entitlements.py
```

O script conserva o inicializador ARM64, 22 corpos de métodos e a lista de chamadas diretas. `report.json` registra hashes das entradas, os 27 pares breed/flag, a reconciliação das flags dos veículos com `ExpansionPacksBuildData`, a cobertura de presets, o fluxo estático de posse/seleção/salvamento e as limitações.

Achados estáticos:

- CarMaker: `CM01 → FamilyCarP246`, `CM02 → RvCarVehicleP235`, `CM04 → JeepCarBreedP232`. O conjunto de flags do inicializador coincide com as três flags que aparecem nas 73 linhas Car da tabela de expansão.
- PetMaker: 6 pares para Cat, 16 para Dog e 2 para Horse. Os nomes de breed nativos conferem com todos os presets extraídos. Cat/Dog `Breed_A` e `Breed_B` não têm entrada de flag; o ramo de ausência de entrada em `CanUseBreed` permite a raça. As entradas mapeadas consultam `InventoryManager.ContainsFlagType`.
- A seleção chama `ChangeBreedType`; o fluxo registra/restaura dados da sessão ou aplica dados padrão e atualiza no próximo frame. `DoneButton`, saída para o lobby e pausa chamam `SaveCharacterData`; `DoneButton` segue para `LevelAvatarData.Save` e carregamento da cena.

Limites: isso é evidência estática, não uma execução do app. REA/Hopper não ficou pronto antes do timeout de bridge; a disassembly local usou os bytes ARM64 do ELF e a metadata nativa. A consulta REA/ADB observou zero dispositivos ligados (`ev_d271bcd7bd54a9dc8c6887e5f5f4e0ad35bcadda309eb4e2469ac402`), portanto cliques, telas de bloqueio/liberação, persistência após reabrir e uso de veículo/pet em cenas não foram observados. A lista dos 254 BuildSettings paths e IDs de filhos T042 já está em `../scene-child-index.json`; conteúdo, vínculos e contratos por cena/prefab ainda aguardam inspeção.
