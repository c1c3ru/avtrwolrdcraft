# Trabalhador A — Reconciliação T022: re-verificação do piloto + recount 36.421

Data: 2026-12-20 ~23:10 -03. Nenhuma escrita no GitHub. Trabalho só local.

## Método

Script próprio, independente (`worker_a.py`, neste diretório): parser ELF64/AArch64
(LOADs, seções RELA, R_AARCH64_RELATIVE) + parser de metadata v31 escritos do
zero — não reutilizei `recon_il2cpp.py` para derivar, apenas li seu formato como
referência de layout e confirmei cada offset por intervalo/divisibilidade.

Cadeia re-derivada por join: token → RID (`token & 0xffffff`) → linha MethodDef
(stride 36, tabela `methods` offset 3467856) → owner/tipo (campo 1 da linha,
tabela `types` stride 88) + nome (campo 0, string table offset 760908) →
slot = `method_pointers_vaddr + (rid-1)*8` → VA via addend da RELA →
file_offset via LOAD executável → primeiros 16 bytes lidos do `.so`.

Codegen module re-derivado por busca: ocorrências da string
`Assembly-CSharp.dll` no `.so` → candidatos RELA cujo addend aponta para o
nome e cujo campo count (+8) == nº de métodos → **candidato único**.

## SHAs conferidos (todos batem com a base verificada)

| insumo | SHA-256 (prefixo) | bytes |
|---|---|---|
| `inputs/libil2cpp.so` | `b63661fa60c2…` | 74.680.624 |
| `inputs/global-metadata.dat` | `1ea14cf5829d…` | 16.072.324 |
| `work/.../metadata_methods.jsonl` | `7d6a73ceae5f…` | 120.743 linhas |
| `work/.../assembly_csharp_methods.jsonl` | `30dbb43d44e8…` | 36.421 linhas |

## R1 — Piloto (5 joins): veredito proposto `accept`, 0 divergências

13 checagens por join (tipo, nome, índice, VA, file_offset, 16 bytes, slot,
flag RELA — contra o `review_navigation_wave2.json` e contra o censo), todas
passando. Módulo re-derivado: `module_vaddr 0x3fccf10`, `name_vaddr 0xb45802`,
`method_count 36421`, `method_pointers_vaddr 0x4280260` — idêntico ao bootstrap.

| token | tipo | nome | idx | slot | VA | file_offset | 16 bytes |
|---|---|---|---|---|---|---|---|
| 0x060054ef | Game.Home.HomePlayButton | LoadPlayScene | 21742 | 0x42aa9d0 | 0x2057fa8 | 0x2053fa8 | fe57bea9f44f01a9332501b0683a5739 |
| 0x060056fe | PWC.GameSceneManager | LoadScene | 22269 | 0x42aba48 | 0x20728d4 | 0x206e8d4 | fe0f1cf8f85f01a9f65702a9f44f03a9 |
| 0x060056ff | PWC.GameSceneManager | LoadSceneImplement | 22270 | 0x42aba50 | 0x2072cc8 | 0x206ecc8 | fe0f1ef8f44f01a9542401d088f65b39 |
| 0x06005708 | PWC.GameSceneManager | GetCurrentWorldSceneName | 22279 | 0x42aba98 | 0x2073238 | 0x206f238 | ff4301d1fe1300f9f65703a9f44f04a9 |
| 0x06006081 | PWC.World.Buildings.WorldBuilding | ClickOnLevel | 24704 | 0x42b0660 | 0x2108e90 | 0x2104e90 | fe0f1df8f65701a9f44f02a9b51f0190 |

(Todos os hex acima foram copiados verbatim da saída mecânica de `worker_a.py`.)

## R2 — Recount 36.421: veredito proposto `accept`, 0 divergências

Re-derivação completa e comparação **linha a linha** das 36.421 linhas do censo
(14 campos por linha: índice, tipo, nome, token, parameter_count, flags,
implementation_flags, slot, generic_container_index, slot VA, flag RELA, VA,
file_offset, 16 bytes) — **0 linhas divergentes**.

| contagem | re-derivado | censo | bootstrap `counts` |
|---|---|---|---|
| total | 36.421 | 36.421 | 36.421 |
| não-nulos | 35.831 | 35.831 | 35.831 |
| nulos | 590 | 590 | 590 |
| VA únicos não-nulos | 35.831 | 35.831 | 35.831 |
| duplicados (alias) | 0 | 0 | — |

- RIDs dos tokens densos 1..36.421, sem falta nem repetição.
- 0 VAs fora do LOAD executável; 0 VAs desalinhados (%4); VA mín 0x1c51210,
  máx 0x23dcc04, ambos dentro do LOAD executável (vaddr 0x1914d6c, 40.374.292 B).
- Amostra mecânica de 50 linhas espalhadas (1, 744, 1488, …, 36421 — lista
  completa em `worker_a_derivation.json`): 0 divergências (redundante com a
  comparação total, registrada por exigência da tarefa).
- `metadata_methods.jsonl`: 120.743 linhas; os 5 pilotos presentes, VAs
  idênticos aos do censo.

### Caracterização bruta dos slots (achado, não divergência)

Todos os 36.421 slots leem qword `0x0` no arquivo — o ponteiro vem
integralmente do addend da RELA `R_AARCH64_RELATIVE`. 35.831 slots têm RELA
(ponteiro não-nulo); os 590 restantes não têm RELA e leem 0. Logo: **não há
linhas sem ponteiro além das 590, nem ponteiros duplicados**.

Nulos: 89 dos 590 têm `generic_container_index != 0xffffffff` (genéricos);
concentrados em interfaces/tipos base (ex.: `SerializableDictionaryBase`2:
23, `ITriangulatable`: 19, `ICATarget`: 19). Causa não classificada.

## Rótulos do header (par 10 / par 11)

Confirmado antes de usar: par 10 (`parameters`, offset 9689088, 1.442.136 B,
stride 12 → 120.178) e par 11 (`fields`, offset 11131224, 1.053.108 B,
stride 12 → 87.759) — **stride 12 para ambos** (FieldDefinition v31 sem
campo token separado; 1.053.108 % 16 = 4, portanto stride 16 seria inválido).
As tabelas não foram usadas na derivação dos joins; apenas verificadas quanto
a intervalo/divisibilidade. Tabelas `types` (par 19, stride 88, 16.859) e
`images` (par 20, stride 40, 96) resolvidas por busca de pares divisíveis e
confirmadas contra os valores do bootstrap.

## Comandos

```sh
sha256sum inputs/libil2cpp.so inputs/global-metadata.dat
sha256sum work/T021__METADATA__tables-verify/{metadata_methods,assembly_csharp_methods}.jsonl
python3 worker_a.py   # gera worker_a_derivation.json (derivações completas)
```

## Não verificado (explícito)

- Semântica de qualquer método (piloto incluído); nenhum corpo decompilado,
  executado ou comparado com fonte.
- Tamanho/extensão de corpo: next-pointer não usado como limite.
- Completude do pai T022 — só o filho PILOT_INDEX + o recount foram
  re-verificados.
- Causa dos 590 nulos (abstrato vs genérico vs compartilhado vs runtime).
- As outras 95 imagens: só o total de linhas (120.743) e os 5 pilotos.
- Indiretos, virtuais/interface, RGCTX, exceções, callbacks, runtime.
- Disassembly LLVM dos 5 pilotos não refeito (bytes brutos re-lidos;
  disassembly pertence ao review).
- `metadata_methods.jsonl` e `assembly_csharp_methods.jsonl` dão 404 no repo:
  a reconciliação depende deles só existirem localmente.

## Resíduos

1. 590 ponteiros nulos sem classificação de causa.
2. Censo e índice cross-image só locais (404 no repo) — dependência de insumo
   local para re-verificação futura.
3. Pai T022 segue pending; nada aqui certifica além do filho PILOT_INDEX e
   do recount.
