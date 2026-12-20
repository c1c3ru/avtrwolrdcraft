# T024/EVENTS/scene-subscribers — notas

Veredito proposto: **accept**. 0 divergências.

## Método

Script: `child5_scene_subscribers.py` (capstone 5.0.7, sem detail mode).
Insumos verificados: `libil2cpp.so` SHA
`b63661fa60c23ebef1c2da4bb5288ad787eb3da36b22d4bdf285401f1643d728`,
`global-metadata.dat` SHA
`1ea14cf5829d5c31e5e967b1608b5701020ab0d24bd4ab69d9f1e2b243467bc6`,
`metadata_methods.jsonl` SHA
`7d6a73ceae5f67589766b8bb7878caed08eb56d1619b1cd55302135482b20eeb`,
mais `method_specs_identity.jsonl` do filho 2 (97.827 specs).

Para cada branch candidato a `add_*` / `remove_*`, o método dono é
desmontado do início até o branch e analisado por um **rastreador de
registradores** sequencial:

- `adrp Rd, #pagina` → `page_regs[Rd] = pagina` (o imediato impresso
  pelo capstone JÁ é o endereço absoluto da página);
- `ldr Rd, [Rb, #off]` com Rb em `page_regs` → `slot_regs[Rd] =
  {got_slot, decoded, usage_addr}`; o slot da GOT contém a relocação
  para a usage entry, e a entry contém o token (tag 3 = MethodDef,
  tag 6 = MethodRef, resolvido via specs do filho 2) ou o ponteiro
  resolvido em runtime;
- `ldr x2, [Rb]` com Rb em `slot_regs` → o ponteiro do método handler
  é carregado em x2 (argumento do `.ctor` do delegate): ref amarrada
  à construção;
- qualquer outra escrita num registrador invalida a entrada dele
  (`written_regs()` por texto — ver "Correções de bug" abaixo).

Uma construção de delegate conta quando há BL para
`System.Action..ctor` (mdi 37309, 0x32cd13c) **ou** para o `.ctor`
instanciado de `UnityAction<Scene, Scene>` (0x305a558, spec 65694 do
filho 2 — resolvido em runtime a partir de
`method_specs_identity.jsonl`, não escrito à mão). O handler provável
de cada aresta é a ref que alimenta o ÚLTIMO ctor antes do branch
(maior site de carga de x2 anterior ao último ctor).

## Resultados

### Arestas provadas — 5/5 confirmadas

| Evento | Inscritor | Handler (ref) | Branch |
|---|---|---|---|
| Stage1 | BackgroundPlanetSoundHandler.Awake | OnBeforeSceneLoadStage1 (mdi 22016) | BL 0x2069294 → add_Stage1 |
| Stage2 | PersistentDataManager.Awake | OnBeforeSceneLoadStage2 (mdi 28227) | B 0x21e0734 → add_Stage2 |
| Stage2 | LevelManager.Awake | OnBeforeSceneLoadStage2 (mdi 33947) | BL 0x2310d64 → add_Stage2 |
| Stage3 | LevelManager.Awake | OnBeforeSceneLoadStage3 (mdi 33948) | BL 0x2310d8c → add_Stage3 |
| activeSceneChanged | GameSceneManager..cctor | OnActiveSceneChanged (mdi 22267) | B 0x2072568 → add_activeSceneChanged |

Detalhe do activeSceneChanged: o alvo do branch 0x2072568 **é o
próprio** `SceneManager.add_activeSceneChanged` (mdi 87582,
0x3cdc02c, UnityEngine.CoreModule.dll) — não um helper. A construção
do delegate passa pelo `.ctor` instanciado de
`UnityAction<Scene, Scene>` (BL em 0x2072540 → 0x305a558), que é o
"helper de construção tipada em 0x305a558" citado na evidência — agora
identificado: spec 65694, `UnityAction`2..ctor` com class_inst
[Scene, Scene], direct pointer 0x305a558.

### Candidatos restantes — 9/9 são inscrições reais

| Site | Dono (Awake) | Handler provável |
|---|---|---|
| 0x1e2987c (B → add_Stage1) | Game.Level.LevelDigHoleArea | OnBeforeSceneLoadStage1 (mdi 11634) |
| 0x1e64304 (BL → add_Stage1) | Game.Level.LevelSpawnOnLevelPostInit | DestroyCurrentItems (mdi 12968) |
| 0x1f04e80 (B → add_Stage1) | Game.Level.WaterSlide.LevelSlideSwitcherHandler | OnBeforeSceneLoadStage1 (mdi 15569) |
| 0x1f14dbc (B → add_Stage1) | Game.Level.Locker.LevelLockerSpawnOnPostInit | DestroyCurrentItems (mdi 12968) |
| 0x2194518 (BL → add_Stage1) | PWC.AvatarSpeech.AvatarSpeechUIMenu | OnBeforeSceneLoadStage1 (mdi 27033) |
| 0x22842dc (BL → add_Stage1) | PWC.Level.LevelKillArea | OnBeforeSceneLoadStage1 (mdi 30797) |
| 0x2319798 (B → add_Stage2) | PWC.Level.LevelScreenshotManager | OnBeforeSceneLoad (mdi 34046) |
| 0x23368c4 (B → add_Stage1) | PWC.Level.LevelNewAvatarManager | OnBeforeSceneLoadStage1 (mdi 34255) |
| 0x233d35c (B → add_Stage3) | PWC.Level.LevelMakerSwitcher | OnBeforeSceneLoadStage3 (mdi 34393) |

Total de assinantes por evento (provados + novos): **Stage1: 1 + 7
= 8; Stage2: 2 + 1 = 3; Stage3: 1 + 1 = 2; activeSceneChanged: 1**.
Nenhum candidato resultou em forwarding ou unknown.

Observações:
- Vários `Awake` constroem mais de um delegate (ex.:
  LevelDigHoleArea.Awake constrói 3 — OnGamePause 11632, OnGameResume
  11633, OnBeforeSceneLoadStage1 11634; LevelNewAvatarManager.Awake
  constrói 6). O handler registrado é sempre o do último ctor antes
  do branch.
- 0x1f14dbc (LevelLockerSpawnOnPostInit) subscreve
  `LevelSpawnOnLevelPostInit.DestroyCurrentItems` (mdi 12968) —
  referência cruzada entre classes, registrada como lida nos bytes.
- `PWC.SafeAction`1.op_Addition` (spec 93904, canonical 0x2f8db74)
  aparece como carga de x2 em 3 candidatos (0x1e64304, 0x22842dc,
  0x23368c4) — mas NÃO é um handler: é o ponteiro do método chamado
  por BL direto (o operador `+` que combina o SafeAction com o
  delegate recém-construído; verificado por disassembly em
  0x1e642a4–0x1e64304). O rastreador registra a carga; a identificação
  do handler usa só a ref que alimenta o último ctor, por isso o
  op_Addition nunca vira handler provável.

### Remoções Stage — 4/4 confirmadas

OnDestroy 0x20694d4 (Stage1), 0x21e0738 (Stage2), 0x2310ee4 (Stage2 e
Stage3): branch para o `remove_*` + construção do delegate com a ref
do handler exato (mesmos mdisi das inscrições). Iguais às de
`scene_unsubscribers.json`, sem divergência.

### Remoção de activeSceneChanged — 6 sites, 5 confirmados + 1 parcial

`remove_activeSceneChanged` = 0x3cdc120 (SceneManager). Varredura por
byte-pattern (B/BL) em todos os segmentos executáveis + verificação
por disassembly:

| Site | OnDestroy dono | Handler provável | Veredito |
|---|---|---|---|
| 0x1c94118 (B) | PazuCore.FileManager | OnActiveSceneChanged (mdi 3881) | confirmed |
| 0x1d38fa0 (B) | PazuCoreAddressables.AFC.AFCActiveSceneChangedHandler | OnActiveSceneChanged (mdi 7265) | confirmed |
| 0x1d6fb00 (BL) | Game.Store.StoreCurrencyRelatedWindowBase | — (nenhuma ref recuperada) | confirmed-partial |
| 0x206b83c (B) | PWC.DragDropItemBase | OnActiveSceneChanged (mdi 22081) | confirmed |
| 0x20af954 (BL) | PWC.ScavengerHunt.ScavengerHuntManager | OnActiveSceneChanged (mdi 23524) | confirmed |
| 0x20d295c (B) | PWC.Multiplayer.MPManager | OnActiveSceneChanged (mdi 24128) | confirmed |

Todos os 6 têm branch válido + BL para o `.ctor` de
`UnityAction<Scene, Scene>` (0x305a558). O site 0x1d6fb00 é parcial
só porque a ref do handler não foi recuperada pelo rastreador (o
ponteiro do método provavelmente chega por outro caminho — carga de
campo ou `mov` — não coberto pelo padrão `ldr x2, [slotReg]`).

## Correções de bug durante a execução (registrado, não escondido)

1. **Imediato do `adrp`**: a primeira versão somava a página do PC
   ao imediato (`page + imm`), mas o capstone imprime o imediato do
   `adrp` JÁ como endereço absoluto da página. Resultado: 0 refs
   resolvidas em todos os métodos (5/5 arestas provadas sem handler
   ref, 9/9 candidatos unknown). Corrigido para `slot = imm + off`,
   verificado contra o slot conhecido 0x41c8240 → usage 0x4319618 →
   token 0x6000ac01 (tag 3, mdi 22016).
2. **Parse da base do `ldr`**: `ldr x2, [x20]` (sem offset) produzia
   base `"x20]"` (o `]` não era removido), que nunca casava com
   `slot_regs`. Corrigido com `rstrip("]")` — esse era o padrão exato
   da carga do ponteiro do handler (`ldr x2, [x20]`).
3. **`regs_write` vazio**: `capstone regs_write` vem vazio mesmo com
   `detail=True` neste build (verificado diretamente), e disassemblar
   com `detail=True` estourou a memória no filho 4 (OOM kill duas
   vezes). A invalidação de registradores usa `written_regs()` por
   texto (allowlist de mnemônicos com destino no primeiro operando;
   ldp/ldxp escrevem também o segundo; bl/blr escrevem x0/x30;
   cbz/cbnz/tbz/tbnz/cmp/tst/str/stp/stur/b/br/ret excluídos porque
   só leem o primeiro operando). Sem detail mode.

## Limites / unknowns

- **Ordem de invocação dos 2 assinantes do Stage2** (PersistentDataManager
  e LevelManager): unknown por construção — a ordem de Awake é
  determinada pelo Unity em runtime.
  (`T024/stage2_invocation_order_runtime_only`)
- **DefaultExecutionOrder não verificado**: o typedef existe
  (`UnityEngine.DefaultExecutionOrder`, 11670) e as tabelas de
  atributos estão localizadas (attributesInfo @16009380, 33.396 B;
  attributeTypes @16042776, 21.608 B; attributeTypesRange @16064384,
  0), mas o layout das entradas não foi decodificado neste passo (o
  T021 só as verificou posicionalmente) — afirmar ausência a partir
  de uma decodificação adivinhada seria o mesmo erro que este projeto
  já rastreia. Fica como pending.
  (`T024/default_execution_order_not_decoded`)
- Runtime validation ausente; T022/T023 não reconciliadas.
- O rastreador de refs cobre o padrão `adrp + ldr [slot] + ldr x2,
  [slotReg]`; refs carregadas por `mov x2, xN` ou por carga de campo
  (como o primeiro delegate em 0x1e642a4, `ldr x2, [x8, #0x1d0]`)
  não são resolvidas para nome — o veredito não depende delas, mas a
  identificação do handler pode ficar incompleta nesses casos
  (ex.: o site parcial 0x1d6fb00).

## Artefatos

- `child5_scene_subscribers.py` — script (corrigido; ver seção acima)
- `scene_subscribers.jsonl` — 26 linhas (5 arestas provadas + 9
  candidatos + 4 remoções Stage + 6 remoções activeSceneChanged + 2
  sinais de ordem Stage2)
- `result.json` — veredito accept, contagens
