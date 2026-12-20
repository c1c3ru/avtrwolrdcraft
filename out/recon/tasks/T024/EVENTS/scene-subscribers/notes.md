# T024/EVENTS/scene-subscribers — notas (Onda B)

Veredito proposto: **accept**. 0 divergências.

A Onda B resolve os dois resíduos da Onda A: (D1) o
`DefaultExecutionOrder` das duas classes do Stage2 foi decodificado e
verificado — ausente nas duas; (D2) o handler da remoção em 0x1d6fb00
foi recuperado por vtable — `OnActiveSceneChanged` (mdi 8548). Todo o
restante é a Onda A, copiado verbatim (`scene_subscribers.jsonl`, 26
linhas, só 3 alteradas: linhas 20, 24, 25).

## Método (Onda A, mantido)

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
registradores** sequencial (`adrp` → página; `ldr [slot]` → GOT →
usage entry → token tag 3/6; `ldr x2, [slotReg]` → ponteiro do handler
em x2, argumento do `.ctor` do delegate). O handler provável de cada
aresta é a ref que alimenta o ÚLTIMO ctor antes do branch.

## D1 — DefaultExecutionOrder (resolvido; ordem é runtime-only)

Script: `scripts/decode_attributes.py`. Decodificador de blobs de
atributo customizado com a semântica exata lida do código-fonte
(Perfare/Il2CppDumper `Il2CppExecutor.cs` `GetConstantValueFromBlob`,
`ReadCompressedInt32`; bombaris34/il2cpp-pdb
`CustomAttributeDataReader.cs`): I4/U4 por inteiro comprimido
(zigzag), 0xFF = índice de tipo, 0x55 ENUM (tipo subjacente),
SZARRAY com comprimento comprimido, STRING com comprimento
comprimido e −1 = null, argumento nomeado com índice negativo =
membro de classe base.

Correção de layout em relação às notes da Onda A: `attributesInfo`
fica em 15661836, **347.544 B = 43.443 entradas de 8 B**, terminando
em 16009380 {token:u32, startIndex:u32} — não 33.396 B — e as regiões
em 16009380/16042776 **não** são attributesInfo/attributeTypes como
rotulado em `t024_common.py` (os valores ali são índices de
método/tipo; identidade desconhecida, fora do escopo). A 43.443ª
entrada é padding (token 0x20000000, startIndex 777029 → 3 bytes
0xCC), não um terminador zero.

Validação global: **43.442/43.442 blobs com consumo exato, 0
falhas**; 0 métodos não-`.ctor`; 0 typedefs declarantes que não
derivam de `System.Attribute` (checagem por cadeia de pais);
tiling das contagens por imagem contíguo; tokens da imagem 0
ordenados; padding da última entrada OK.

Alvos (bisect no array completo de attributesInfo):
- `PWC.PersistentData.PersistentDataManager`, token 0x2001342 —
  AUSENTE (vizinhos: anterior 0x200133d, próximo 0x2001345, índice
  1455);
- `PWC.Level.LevelManager`, token 0x200172c — AUSENTE (vizinhos:
  anterior 0x2001728, próximo 0x200172d, índice 1825).

Nenhuma das duas classes carrega QUALQUER atributo customizado —
portanto nenhum `DefaultExecutionOrder` (typedef 11670, token
0x200012b, byval 19370). Controle positivo: `DefaultExecutionOrder`
ocorre exatamente 3× em todo o metadata, sempre em tipos aninhados
gerados pelo compilador: `Game.World.HolidayGameModeButton+<>c__DisplayClass17_0`
(token 0x200068d, ordem +1), `PazuCore.ScreenLoader+<StartSlideAnimation>d__23`
(token 0x2000221, ordem −100 — prova que o zigzag funciona),
`LevelCADogBallHandler+<ThrowDogBall>d__11` (token 0x2000027, ordem
+1).

**Conclusão D1: nenhum sinal estático de ordem; a ordem de
invocação dos 2 assinantes do Stage2 é Unity-default/runtime-only,
indeterminável estaticamente.** O unknown
`T024/default_execution_order_not_decoded` está RESOLVIDO e foi
removido de `unknown_ids`; `T024/stage2_invocation_order_runtime_only`
permanece como limitação documentada (a ordem em si continua
desconhecida — por construção, não por falta de checagem).
Evidência: `default_execution_order.json`.

## D2 — handler da remoção em 0x1d6fb00 (resolvido; 6/6 confirmados)

Script: `scripts/resolve_d2_vtable.py` → `d2_vtable_evidence.json`
(veredito `confirmed`, reproduzível por re-execução).

Site: BL 0x1d6fb00 → `remove_activeSceneChanged` (0x3cdc120), dono
`Game.Store.StoreCurrencyRelatedWindowBase.OnDestroy` (mdi 8547,
vaddr 0x1d6fa58, extent 228 B). Disassembly do início ao branch:

- `ldr x8, [x19]` (0x1d6fac0) — x8 = [this] = `Il2CppClass*`;
- `ldr x2, [x8, #0x1b0]` (0x1d6fad0) — o handler chega por **carga
  de VTABLE**, não por GOT (por isso o rastreador da Onda A não o
  recuperou);
- `bl 0x305a558` (0x1d6fae4) — `.ctor` instanciado de
  `UnityAction<Scene, Scene>`.

Prova de que x2 é `MethodInfo*` (não ponteiro de código): o `.ctor`
faz `ldr x8, [x2, #8]` (virtualMethodPointer) → delegate+0x10,
`str x2, [x0, #0x28]` (delegate->method), `str x1, [x0, #0x20]`
(delegate->target), `ldrb w22, [x21, #0x52]` (parameters_count; `cmp
w22, #2`). Layout `MethodInfo` 2022.3: methodPointer 0x00,
virtualMethodPointer 0x08, invoker_method 0x10, name 0x18, klass
0x20, return_type 0x28, parameters 0x30, token 0x48, flags 0x4C,
iflags 0x4E, slot 0x50, parameters_count 0x52.

`offsetof(Il2CppClass, vtable)` = **0x138** para Unity 2022.3
(header 2022.3.8f1, MlgmXyysd/libil2cpp; `Il2CppType` 16 B; handles
são ponteiros). Âncora independente: o próprio OnDestroy (e o
`.cctor` confirmado) faz `ldr w8, [x0, #0xe0]; cbnz w8, skip; bl
<init>` — 0xe0 é exatamente `cctor_finished_or_no_cctor`. O header
do js6pak/libil2cpp-archive é de layout MAIS NOVO — não usar.

Slot = (0x1b0 − 0x138 − 8) / 16 = **7** (o −8 é o campo `method`
dentro de `VirtualInvokeData` {methodPtr, method}, 16 B). A carga lê
`vtable[7].method` = MethodInfo* do slot 7.

`vtableMethods` do typedef 1481
(`StoreCurrencyRelatedWindowBase`, token 0x20005ca, vtable_start
14522, vtable_count 9; entradas codificadas como usage:
tag=(v>>29)&7, index=(v>>1)&0xFFFFFFF): slot 0
`UnityEngine.Object.Equals` (87036), 1 `System.Object.Finalize`
(40439), 2 `UnityEngine.Object.GetHashCode` (87035), 3
`UnityEngine.Object.ToString` (87069), 4 `PWC.Window.CloseWindow`
(4843), 5 OnDestroy (8547), 6 Awake (8546), **7
OnActiveSceneChanged (8548)**, 8 `OnCurrencyBalanceChangedPostClaim`
(8549). Confirmação independente: o campo `slot` da
MethodDefinition (u16 no offset 32 da linha de 36 B): 8546→6,
8547→5, 8548→7, 8549→8 — todos batem com a tabela.

Assinatura (parâmetros via tabela de parameters em 9689088 — a
região rotulada `fields`; os rótulos `parameters`/`fields` do
cabeçalho estão trocados; 120.178 entradas × 12 B; entrada =
(nameIndex, token, typeIndex); parameterStart = row[4], confirmado
pela soma cumulativa dos parameter_count = 6541): `OnActiveSceneChanged`
tem 2 parâmetros, `scene1: UnityEngine.SceneManagement.Scene`,
`scene2: UnityEngine.SceneManagement.Scene` — exatamente (Scene,
Scene), o esperado por `UnityAction<Scene, Scene>`. Os outros 5
handlers confirmados também se chamam `OnActiveSceneChanged` com 2
parâmetros.

Leitura alternativa (slot 8) exigiria VTABLE_OFF=0x130 (impossível
pelo header) e faria x2 ser ponteiro de código — contradiz o uso de
x2 como MethodInfo* pelo `.ctor`. Excluída.

**Handler = `Game.Store.StoreCurrencyRelatedWindowBase.OnActiveSceneChanged`
(mdi 8548). Site passa a `confirmed`; 6/6 remoções de
activeSceneChanged confirmadas.**

## Resultados (Onda A, mantidos)

### Arestas provadas — 5/5 confirmadas

| Evento | Inscritor | Handler (ref) | Branch |
|---|---|---|---|
| Stage1 | BackgroundPlanetSoundHandler.Awake | OnBeforeSceneLoadStage1 (mdi 22016) | BL 0x2069294 → add_Stage1 |
| Stage2 | PersistentDataManager.Awake | OnBeforeSceneLoadStage2 (mdi 28227) | B 0x21e0734 → add_Stage2 |
| Stage2 | LevelManager.Awake | OnBeforeSceneLoadStage2 (mdi 33947) | BL 0x2310d64 → add_Stage2 |
| Stage3 | LevelManager.Awake | OnBeforeSceneLoadStage3 (mdi 33948) | BL 0x2310d8c → add_Stage3 |
| activeSceneChanged | GameSceneManager..cctor | OnActiveSceneChanged (mdi 22267) | B 0x2072568 → add_activeSceneChanged |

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

### Remoções Stage — 4/4 confirmadas

OnDestroy 0x20694d4 (Stage1), 0x21e0738 (Stage2), 0x2310ee4 (Stage2 e
Stage3): branch para o `remove_*` + construção do delegate com a ref
do handler exato (mesmos mdisi das inscrições).

### Remoção de activeSceneChanged — 6 sites, 6 confirmados

| Site | OnDestroy dono | Handler provável | Veredito |
|---|---|---|---|
| 0x1c94118 (B) | PazuCore.FileManager | OnActiveSceneChanged (mdi 3881) | confirmed |
| 0x1d38fa0 (B) | PazuCoreAddressables.AFC.AFCActiveSceneChangedHandler | OnActiveSceneChanged (mdi 7265) | confirmed |
| 0x1d6fb00 (BL) | Game.Store.StoreCurrencyRelatedWindowBase | OnActiveSceneChanged (mdi 8548) | confirmed (D2, vtable) |
| 0x206b83c (B) | PWC.DragDropItemBase | OnActiveSceneChanged (mdi 22081) | confirmed |
| 0x20af954 (BL) | PWC.ScavengerHunt.ScavengerHuntManager | OnActiveSceneChanged (mdi 23524) | confirmed |
| 0x20d295c (B) | PWC.Multiplayer.MPManager | OnActiveSceneChanged (mdi 24128) | confirmed |

## Limites / unknowns

- **Ordem de invocação dos 2 assinantes do Stage2**
  (PersistentDataManager e LevelManager): unknown por construção —
  a ordem de Awake é determinada pelo Unity em runtime. D1 provou
  que não há sinal estático (nenhum `DefaultExecutionOrder` em
  nenhuma das duas classes); o que resta é só a limitação em si.
  (`T024/stage2_invocation_order_runtime_only`)
- Runtime validation ausente; T022/T023 não reconciliadas.
- O rastreador de refs cobre o padrão `adrp + ldr [slot] + ldr x2,
  [slotReg]`; refs carregadas por `mov x2, xN` ou por carga de campo
  não são resolvidas para nome — o site 0x1d6fb00 era esse caso e
  foi resolvido por vtable (D2); o limite do rastreador permanece
  para outros padrões de carga.

## Artefatos

- `scene_subscribers.jsonl` — 26 linhas (5 arestas provadas + 9
  candidatos + 4 remoções Stage + 6 remoções activeSceneChanged + 2
  sinais de ordem Stage2; 3 linhas alteradas vs Onda A)
- `result.json` — veredito accept, contagens
- `default_execution_order.json` — evidência D1
- `d2_vtable_evidence.json` — evidência D2
- `scripts/decode_attributes.py` — decodificador de atributos (D1)
- `scripts/resolve_d2_vtable.py` — resolução por vtable (D2)
- `scripts/build_scene_subscribers_b.py` — montagem do JSONL da Onda B
