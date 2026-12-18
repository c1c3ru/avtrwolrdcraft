# T021/PAIR/paths — notas de execução (trabalhador A, Onda A)

## O que foi verificado

- **Enumeração mecânica** de todos os caminhos `out/recon/il2cpp/*` e `assets/*.apk`
  que tocam o T021, nas fontes listadas no aceite: registro do pai e dos 11
  filhos do fragmento vivo rev2339, `scope`/`input_refs` do filho PAIR done,
  `inputs`/`index_paths` do bootstrap, `input_pair` do review, matriz T004,
  `navigation_contract.json`, `baseline.json` e seção T021 do plano.
  Resultado: **13 caminhos obsoletos mapeados** (8 arquivos + 1 variante de
  caminho + 1 caminho de exemplo da matriz + 1 membro ZIP + 2 prefixos/glob).
- **25 sondas HEAD**, uma a uma com pausa de 1 s, via
  `raw.githubusercontent.com`, **pinadas no HEAD vivo** (SHA na URL):
  10× 404 nos obsoletos, 15× 200 nos reais. Nenhum 429.
- **10 arquivos pequenos re-baixados frescos no HEAD vivo** e re-hashados:
  todos conferem byte a byte com os SHAs registrados em 13/12 (zero drift).
- **Q2 (outros registros que citam os mesmos caminhos):** verificado vivo no
  shard T022 (3 refs em `T022/PILOT_INDEX/b63661fa60c2`); contagem de apoio no
  instantâneo rev2210 (725 tarefas em 8 grupos; lista completa de ids em
  `other_records_citing_stale_paths.json`). O instantâneo rev2210 **não** é
  vivo — a fila viva é sharded e um grep vivo completo exigiria baixar os 60
  shards, fora do escopo deste filho.

## Adaptação registrada (divergência vs aceite)

- O aceite cita HEAD `5b583264` (13/12). A main avançou para
  `fe652d280ecf7774804e0fc7992fc03e4d88c68f` (merge PR #240, T026 lote 26,
  18/12 11:31:50Z, obtido via `api.github.com/.../commits/main`). Todas as
  verificações foram feitas contra o HEAD vivo; `5b583264` fica como
  referência histórica no manifesto.

## Divergências encontradas

- `out/recon/metadata_methods.jsonl` (sem o prefixo `il2cpp/`) e
  `il2cpp_in/global-metadata.dat` (exemplo da matriz T004): caminhos obsoletos
  adicionais fora da lista estrita do aceite; mapeados como fora do repo.
- `assets/split_UnityDataAssetPack.apk` aparece no inventário do baseline mas
  **não** é insumo do T021: registrado em `observed_but_out_of_scope`, sem
  mapeamento reivindicado.
- `assets/bin/Data/Managed/Metadata/global-metadata.dat` não é caminho de
  repo: é o nome do membro ZIP dentro de `apk/base.apk`.

## Pendente

- Nada pendente neste filho. Revisão independente (por outro agente) ainda
  não ocorreu — nenhum registro da fila foi reescrito, conforme o escopo.

## Artefatos

- `path_corrections.json` — manifesto (gerador: `work/scripts/build_path_corrections.py`, Python stdlib; SHA do gerador registrado na proveniência do manifesto).
- `other_records_citing_stale_paths.json` — lista completa de ids (rev2210).
- `result.json` — veredito proposto: **accept**.
