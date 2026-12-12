# 020001fa — PazuCore.FileManager::<TryLoadAudioClipInternal>d__64

**Contrato:** local completo (não parcial) — pronto para revisão. Escopo: grafo local
condicionado apenas; `semantic_completion: false`.

## 1. Evidência

| arquivo | SHA-256 |
|---|---|
| census.json | `01b2ccd4644bddd4f236e7a68543f3e5ce286155f60ba432e5ca71386a4c9085` |
| census.bin | `120010c591879a3ca0ce59223a8ff54683896fb8512db4d31385636ef09728b5` |
| owner.cs | `572b92899266715e17d4e300f890d023ac4e2c035db8d001173fd43fb3c75fb4` |
| move-next.asm.txt | `d08f8d4d5b6f1df4267e59e1f7bc92ffc8dace16b0847a0e51073f8a640f2d8d` |

- Método: `method_definition_index` 3945, token `0x06000f6a`, vaddr `0x1c985a0`.
- Janela MoveNext: `0x1c985a0..0x1c98900` (864 bytes).
- Classe: `<TryLoadAudioClipInternal>d__64`, linhas 94–133; 7 campos (+0x10 state,
  +0x18 current, +0x20 fileName, +0x28 assign, +0x30 <>4__this, +0x38 <>8__1,
  +0x40 <path>5__2). Fábrica: linhas 358–359
  (`private IEnumerator TryLoadAudioClipInternal(string fileName, Action<AudioClip> assign)`).
- Display class `<>c__DisplayClass64_0` linhas 42–50 (`audioClip` +0x10, linha 44;
  `b__0` linha 48). `GetAudioClipPath` linha 284.
- Base: main HEAD `91983211`, tasks.json revisão 2124 (SHA `40c16953…`).

## 2. Medidas (re-medidas do desassembly, não copiadas do censo)

- **Linear:** 216 instruções; **38 calls** (36 BL + 2 BLR); **23 taken edges**
  (strict taken); **1 RET** (0x1c988f4); **0 BR**.
- **Censo alcançável:** 216 instruções, 38 calls, 23 taken — **re-verificado
  216/216, 38/38, 23/23**. O censo cobre a janela inteira; nenhuma divergência.
- Sumidouros: null `0x1b88980` em 0x1c988f8 (7 cbz) e bounds `0x1b88988` em
  0x1c988fc (5 sites: 1 cbz + 4 b.ls) — última instrução da janela.
- Metadados do censo (`metadata_targets`) provam `file_offset == vaddr - 0x4000`
  (ex.: Object..ctor 0x339a46c → 0x339646c); `methods.move.file_offset` derivado:
  `0x1c945a0`.
- `file_offset_derived: true`.

## 3. Dispatch — direto, sem jump table

- `ldr state` 0x1c9863c; `cmp #1`; `b.eq` 0x1c986b4 (estado 1); `cbnz` 0x1c988e4
  (outros estados → false). Estados 0 e 1 totalmente atribuídos;
  `unassigned_case_bodies` vazio; **não há U12**.

## 4. Fluxo

- **Estado 0:** `state=-1`; aloca `<>8__1` (+0x38, Object..ctor 0x339a46c);
  `String.IsNullOrEmpty(fileName)`. Se nulo/vazio: `Utils.SystemLogError` →
  caminho compartilhado assign(null) → false. Se presente:
  `GetAudioClipPath(< >4__this, fileName)` → `<path>5__2` (+0x40);
  `File.Exists(path)`. Se não existe: assign(null) → false. Se existe: limpa
  `<>8__1.audioClip` (+0x10); `String.Concat` (prefixo + path) constrói a URL;
  aloca um objeto e passa com a URL ao helper 0x2889574; `Utils.DownloadAudioClip`
  → coroutine em Current (+0x18); `state=1`; **return true (único yield)**.
- **Estado 1:** `state=-1`; `UnityEngine.Object.op_Equality(audioClip, null)`.
  Se o clip **não** é nulo: caminho 0x1c988c0 — `assign(audioClip)` via BLR →
  false. Se o clip é nulo: helper 0x1b887cc (x0 = estático, w1 = 5) devolve um
  objeto cujo campo +0x18 é checado como comprimento (1..4) enquanto 5 slots
  (+0x20..+0x40) são preenchidos com [estático], fileName, [estático], path,
  [estático]; `String.Concat(array)`; `Utils.SystemLog`; caminho compartilhado
  assign(null) → false.
- **Término:** estado 1 sempre invoca `assign` (com o clip ou com null após o
  log) e retorna false; state permanece -1; Current nunca é limpo no caminho
  medido.
- **Entrada guard:** 10 BL 0x1b886e8 (0x1c985c4–0x1c98630), flag [x20,#0xc62].
- **Dispose / get_Current / Reset / .ctor:** não medidos (identidade apenas,
  stubs owner.cs linhas 117–131).

## 5. Divergências

- **Nenhuma.** O censo alcançável cobre a janela inteira (216/216) e não há
  região posterior, jump table ou corpo não atribuído.

## 6. Unknowns (U1–U11; sem U12)

- **U1** — sumidouros 0x1b88980 (null, 7 cbz) e 0x1b88988 (bounds, 5 sites):
  semântica exata desconhecida.
- **U2** — helpers sem metadados 0x1b887cc (formato de alocação de array de 5,
  hipótese **não provada**) e 0x2889574; guard 0x1b8885c (1 call); identidades
  das classes inicializadas por 0x1b886e8.
- **U3** — semântica do scheduler Unity do yield (coroutine aninhada).
- **U4** — corpos dos callees gerenciados (IsNullOrEmpty, SystemLogError,
  op_Equality, Concat ×2, SystemLog, GetAudioClipPath, File.Exists,
  DownloadAudioClip) e do alvo do delegate `assign`.
- **U5** — regiões de exceção e corpos completos (só MoveNext medido).
- **U6** — internals dos helpers 0x1b886e8 (×10), 0x1b88970 (×2), 0x1b88694 (×9),
  0x1b887cc (×1).
- **U7** — Dispose/StopCoroutine/destruição do host (Dispose **não** é
  afirmado como RET único — o achado do piloto pertence a outras máquinas).
- **U8** — fábrica/.ctor/Dispose/get_Current/Reset além dos stubs.
- **U9** — dependência condicional T022–T025 (T024 não reconciliada, T025
  parcial, T022/T023 não examinados); a certificação final depende deles; o
  trabalho delimitado **não** espera a conclusão deles.
- **U10** — identidades dos estáticos (conteúdos das strings, array de 5
  strings, objeto de 0x2889574, alvo do `assign`).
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
