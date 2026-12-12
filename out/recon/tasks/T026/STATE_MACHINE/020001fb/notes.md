# 020001fb — PazuCore.FileManager::<TryLoadSharedAudioClip>d__56

**Contrato:** local completo (não parcial) — pronto para revisão. Escopo: grafo local
condicionado apenas; `semantic_completion: false`.

## 1. Evidência

| arquivo | SHA-256 |
|---|---|
| census.json | `a646c16b7e853933869c3c0c83272299b231442249c101a4f9672cc3ae0131b7` |
| census.bin | `bcbcae66a43fc7098033b0b9da8336ac80e0cf72c6e654f86533ee65eb43df5a` |
| owner.cs | `572b92899266715e17d4e300f890d023ac4e2c035db8d001173fd43fb3c75fb4` |
| move-next.asm.txt | `7beffe835779a7236c41f9041997621d2d7bf87eaac104fd614a32dd798c46b8` |

- Método: `method_definition_index` 3951, token `0x06000f70`, vaddr `0x1c9894c`.
- Janela MoveNext: `0x1c9894c..0x1c98dcc` (1152 bytes).
- Classe: `<TryLoadSharedAudioClip>d__56`, linhas 136–175; 7 campos (+0x10 state,
  +0x18 current, +0x20 fileName, +0x28 assign, +0x30 <>4__this, +0x38 <>8__1,
  +0x40 <path>5__2). Fábrica: linhas 361–362
  (`public IEnumerator TryLoadSharedAudioClip(string fileName, Action<AudioClip> assign)`).
- Display class `<>c__DisplayClass56_0` linhas 31–37 (`audioClip` +0x10, linha 33;
  `b__0` linha 37). `GetSharedAudioClipPath` linha 290.
- Base: main HEAD `91983211`, tasks.json revisão 2124 (SHA `40c16953…`).

## 2. Medidas (re-medidas do desassembly, não copiadas do censo)

- **Linear (janela inteira):** 288 instruções; **57 calls** (54 BL + 3 BLR);
  **32 taken edges** (strict taken); **1 RET** (0x1c98c3c); **0 BR**.
- **Censo alcançável:** 288 instruções, 57 calls, 32 taken — **re-verificado
  288/288, 57/57, 32/32**.
- **MoveNext próprio:** 240 instruções / 44 calls / 28 taken (0x1c9894c..0x1c98d0c).
  O restante é a região posterior (ver §5).
- Sumidouros: null `0x1b88980` em dois stubs (0x1c98d04: 7 cbz; 0x1c98d0c: 1 cbz)
  e bounds `0x1b88988` em 0x1c98d08 (5 sites: 1 cbz + 4 b.ls).
- Metadados do censo (`metadata_targets`) provam `file_offset == vaddr - 0x4000`
  (ex.: IsAndroidBuild 0x1cb0970 → 0x1cac970); `methods.move.file_offset` derivado:
  `0x1c9494c`.
- `file_offset_derived: true`.

## 3. Dispatch — direto, sem jump table

- `ldr state` 0x1c989f4; `cmp #1`; `b.eq` 0x1c98a2c (estado 1); `cbnz` 0x1c98c2c
  (outros estados → false). Estados 0 e 1 totalmente atribuídos;
  `unassigned_case_bodies` vazio; **não há U12**.

## 4. Fluxo

- **Estado 0:** `state=-1`; `String.IsNullOrEmpty(fileName)`. Se nulo/vazio:
  `SystemLogError` (estático +0xbb0) → assign(null) → false. Se presente:
  `Utils.IsAndroidBuild()` — **se Android: `SystemLogError` (estático +0xbd8) →
  assign(null) → false no primeiro call** (medido, não assumido). Se não
  Android: aloca `<>8__1` (+0x38, Object..ctor 0x339a46c);
  `String.IsNullOrEmpty([<>4__this,#0x30])` — o significado do campo
  FileManager+0x30 é desconhecido (U10); se nulo/vazio: `SystemLogError`
  (estático +0xa40) → assign(null) → false. Se presente:
  `GetSharedAudioClipPath(< >4__this, fileName)` → `<path>5__2` (+0x40);
  `File.Exists(path)`. Se não existe: assign(null) → false. Se existe: limpa
  `<>8__1.audioClip` (+0x10); aloca um objeto e passa com `<>8__1` ao helper
  0x2889574; `Utils.DownloadAudioClip(path, helper result)` → coroutine em
  Current (+0x18); `state=1`; **return true (único yield)**. Ao contrário do
  irmão 020001fa, **nenhum `String.Concat` de URL é construído** — o path vai
  direto para `DownloadAudioClip`.
- **Estado 1:** `state=-1`; `UnityEngine.Object.op_Equality(audioClip, null)`.
  Se o clip **não** é nulo: caminho 0x1c98b6c — `assign(audioClip)` via BLR e,
  **diferente de 020001fa, limpa `<>8__1` (+0x38) e `<path>5__2` (+0x40) com
  write barriers** → false. Se o clip é nulo: helper 0x1b887cc (x0 = estático,
  w1 = 5) devolve um objeto cujo campo +0x18 é checado como comprimento (1..4)
  enquanto 5 slots (+0x20..+0x40) são preenchidos com [estático +0xa78],
  fileName, [estático +0xa10], path, [estático +0xf0]; `String.Concat(array)`;
  `Utils.SystemLog`; assign(null) → false.
- **Término:** estado 1 sempre invoca `assign` (com o clip ou com null após o
  log) e retorna false; state permanece -1; Current nunca é limpo no caminho
  medido.
- **Entrada guard:** 11 BL 0x1b886e8 (0x1c98970–0x1c989e8), flag [x20,#0xc63].
- **Dispose / get_Current / Reset / .ctor:** não medidos (identidade apenas,
  stubs owner.cs linhas 159–173).

## 5. Divergências

- **`census_sweep_includes_following_method_head`** (precedente: 020001f9):
  o censo alcançável inclui uma região posterior 0x1c98d10..0x1c98dcc
  (47 instruções, 13 calls, 4 taken edges) alcançada só por fallthrough da
  chamada ao sumidouro null BL 0x1b88980 em 0x1c98d0c, sob a hipótese
  all-calls-may-return do censo. A região não tem prólogo, não tem ret e
  termina no fim da janela; lê `[x19,#0x40]` (path) e termina com
  `String.Concat` (3 params, token 0x0600023e) + `Utils.SystemLogException`
  (token 0x0600120d) antes de saltar de volta para 0x1c98c10 (cauda
  compartilhada assign(null) do MoveNext — consistente com tail-merging de
  um bloco idêntico, **não** é prova de que a região seja MoveNext). É, com
  maior probabilidade, o início do método seguinte (um handler de
  exceção/callback); suas calls estão listadas, **não** atribuídas ao
  MoveNext, e nenhuma transição foi construída a partir dela.

## 6. Unknowns (U1–U11; sem U12)

- **U1** — sumidouros 0x1b88980 (null, 8 cbz em dois stubs) e 0x1b88988
  (bounds, 5 sites): semântica exata desconhecida.
- **U2** — helpers sem metadados 0x1b887cc (formato de alocação de array de 5,
  hipótese **não provada**) e 0x2889574; guard 0x1b8885c (1 call); identidades
  das classes inicializadas por 0x1b886e8; helpers da região posterior
  (0x3f939e0, 0x3f939f0, 0x3f93aa0, 0x3f93ab0, 0x1b886fc, 0x1b88dac, 0x1c4d150,
  0x1914dc0).
- **U3** — semântica do scheduler Unity do yield (coroutine aninhada).
- **U4** — corpos dos callees gerenciados (IsNullOrEmpty ×2, IsAndroidBuild,
  SystemLogError, op_Equality, Concat, SystemLog, GetSharedAudioClipPath,
  File.Exists, DownloadAudioClip) e do alvo do delegate `assign`.
- **U5** — regiões de exceção e corpos completos (só MoveNext medido).
- **U6** — internals dos helpers 0x1b886e8 (×11), 0x1b88970 (×2), 0x1b88694 (×11),
  0x1b887cc (×1).
- **U7** — Dispose/StopCoroutine/destruição do host (Dispose **não** é
  afirmado como RET único — o achado do piloto pertence a outras máquinas).
- **U8** — fábrica/.ctor/Dispose/get_Current/Reset além dos stubs.
- **U9** — dependência condicional T022–T025 (T024 não reconciliada, T025
  parcial, T022/T023 não examinados); a certificação final depende deles; o
  trabalho delimitado **não** espera a conclusão deles.
- **U10** — identidades dos estáticos (conteúdos das strings, array de 5
  strings, objeto de 0x2889574, alvo do `assign`, campo FileManager+0x30,
  identidade da região posterior).
- **U11** — cobertura global (este contrato cobre exatamente uma máquina).

## 7. Ressalvas

- A hipótese "0x1b887cc aloca string[5]" é evidência circunstancial
  (comprimento em +0x18 checado 1..4, 5 slots preenchidos, passado a
  `String.Concat(string[])`) e está registrada como hipótese em U2/U10,
  **nunca** como afirmação.
- A janela termina no próximo início de metadados (limite de inspeção), não
  é prova de extensão do corpo.
- Nada foi enviado ao GitHub; só `result.json` + `notes.md` + `claim.json`
  irão para o pacote de envio depois.
