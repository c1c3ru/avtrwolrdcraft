# T023/DELEGATES/layout — notes

## Veredito proposto: accept-partial

Contrato de layout de `MulticastDelegate`/`Delegate` estabelecido:
13 campos de `Delegate` (+0x10–+0x70) + `delegates[]` (+0x78), declarados
no Cpp2IL e corroborados por nome/ordem/token no metadata; o idioma de
invoke re-medido em 467 ocorrências. Achado material: o rótulo candidato
do doc de Stage para +0x40 (`m_target`) está errado — +0x40 é
`method_code`; `m_target` é +0x20 e não é carregado pelo idioma.
Alvos por site seguem unknown (runtime). Nada marcado done.

## Método

1. `tools/recon_stage_dispatch.py` lido antes de usar (conforme a tarefa):
   tabela `STAGES`, `DELEGATE_FIELD_OFFSETS`, `IDIOM_WORDS`, `scan_idiom`.
2. Downloads frescos via raw: `Delegate.cs`, `MulticastDelegate.cs`
   (mscorlib), `stage_dispatch.json` (SHA fresco = cópia local = SHA do
   `base_T023`: `4910504a…`).
3. Cópias locais de `RECON_STAGE_DELEGATE_INVOKE.md` e
   `RECON_RUNTIME_HELPERS_2026-11-23.md` verificadas por SHA contra o
   `base_T023` (`0af6bab0…`, `cfd4ae09…`).
4. Recontagem própria do idioma (scan exato de 4 words sobre os segmentos
   LOAD executáveis) e releitura das words dos 3 estágios no `.so` com o
   delta 0x4000 re-medida.
5. Nomes/ordem/tokens dos campos lidos da tabela `fields` do metadata
   local (stride 12, token em +8).

## Provas

### Campos — `Delegate.cs` (mscorlib), corroborados pelo metadata

| offset | campo | token |
|---|---|---|
| 0x10 | method_ptr | 0x0400067a |
| 0x18 | invoke_impl | 0x0400067b |
| 0x20 | m_target | 0x0400067c |
| 0x28 | method | 0x0400067d |
| 0x30 | delegate_trampoline | 0x0400067e |
| 0x38 | extra_arg | 0x0400067f |
| 0x40 | method_code | 0x04000680 |
| 0x48 | interp_method | 0x04000681 |
| 0x50 | interp_invoke_impl | 0x04000682 |
| 0x58 | method_info | 0x04000683 |
| 0x60 | original_method_info | 0x04000684 |
| 0x68 | data | 0x04000685 |
| 0x70 | method_is_virtual (bool) | 0x04000686 |

`MulticastDelegate.cs`: `delegates[]` em +0x78 (1 campo no metadata,
token 0x040006a8). A ordem dos campos no metadata é exatamente a do
`.cs`, com tokens densos — a declaração Cpp2IL e o metadata concordam
em nomes e ordem; os offsets vêm só do Cpp2IL (o metadata não guarda
offsets).

### Idioma de invoke — re-medido

Sequência exata de 4 words:

```
0xf9400d09  ldr x9, [x8, #0x18]   ; invoke_impl -> alvo do blr
0xf9402100  ldr x0, [x8, #0x40]   ; method_code -> 1º argumento
0xf9401501  ldr x1, [x8, #0x28]   ; method     -> 2º argumento
0xd63f0120  blr x9
```

- Total re-medido: **467** (igual ao `stage_dispatch.json`); 5 primeiras
  e 5 últimas ocorrências idênticas às do relatório.
- Os 3 starts de Stage (`0x2072b64`, `0x2072b94`, `0x2072bc4`) estão no
  conjunto de hits.
- Words dos 3 estágios re-lidas do `.so` (ex.: Stage1
  `0x2072b54: 0xf94002e0` = `ldr x0,[x23]`; `0x2072b58: 0xf9405c08` =
  `ldr x8,[x0,#0xb8]` (static_fields); `0x2072b5c: 0xf9400108` =
  `ldr x8,[x8,#0x0]`; `0x2072b60: 0xb40000c8` = `cbz x8, +0x18`;
  `0x2072b70: 0xd63f0120` = `blr x9`). Stage2 usa campo `+0x8`
  (`0xf9400508`), Stage3 `+0x10` (`0xf9400908`) — conferem com o doc.

### Correção D-DEL-1 (achado principal)

O doc `RECON_STAGE_DELEGATE_INVOKE.md` rotula +0x40 como `m_target`
(candidato) e +0x28 como `method` (candidato). Pelo `Delegate.cs`
corroborado pelo metadata:

- +0x28 = `method` ✓ (o doc acerta aqui);
- +0x40 = `method_code`, **não** `m_target`;
- `m_target` = +0x20, e **não é carregado pelo idioma** em nenhuma das
  467 ocorrências.

Ou seja: o `blr x9` recebe `(method_code, method)` em `(x0, x1)`, e não
`(target, method)`. O próprio doc já marcava os rótulos como candidatos
não confirmados contra o header desta build — esta medição os refina;
os offsets medidos não mudam. Nenhum alvo de delegate foi presumido por
nome: os handlers de Stage2 (PersistentDataManager, LevelManager) são
propriedade do objeto delegate construído pelos `add_*`, não destes
call sites.

## Resíduos

- R-DEL-1: 10 dos 13 campos sem observação de uso em assembly neste passo.
- R-DEL-2: `delegates[]` +0x78 sem caminhada de invocation-list observada.
- R-DEL-3: cross-check com o dicionário do Grupo A pendente.

## Próximos passos

Ver `result.json` (`next_steps`).

## Cross-check com o dicionário do Grupo A (feito 2026-12-20)

Sem sobreposição: `System.Delegate` e `System.MulticastDelegate` têm 0
linhas no dicionário (só 7 linhas mscorlib no total; cobertura parcial,
2.248/11.413 arquivos verificados). O dicionário nem confirma nem refuta
os offsets de Delegate; D-DEL-1 segue apoiada em `Delegate.cs` +
ordem/tokens do metadata + loads do idioma.
