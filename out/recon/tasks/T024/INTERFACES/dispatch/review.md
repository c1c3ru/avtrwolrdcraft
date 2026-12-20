# Revisão independente — T024/INTERFACES/dispatch

**Veredito: pending — SUSTENTADO.** O acceptance exige, por interface call
site, o conjunto de implementações possíveis com proveniência do censo de
vtables + metadata. O censo de vtables **existe em disco agora**, mas o
join por site **não é possível a partir dos artefatos entregues** — falta
o passo de decodificação por site. Nada aqui deve ser forçado para
accept/accept-partial. O que foi entregue (inventário BLR + caso
HomePlayButton) verifica integralmente.

## Método da revisão

- Recontagem independente de `blr_inventory.jsonl` (83.719 linhas) e
  comparação de conjuntos com `shared/blr_sites.jsonl` (83.719 — conjuntos
  de sites idênticos).
- Verificação por bytes do caso HomePlayButton em `libil2cpp.so` (SHA
  `b63661fa…` conferido): palavra em `0x2058174`, desassembly do método
  `LoadPlayScene`, entradas `.rela.dyn` via `readelf -r`, qword no
  endereço do addend com o mapeamento correto de seção (`.data`,
  delta 0x8000 — não 0x4000), e os outros dois GOT slots do método.
- Verificação do censo de vtables em disco: `result.json`
  (`types_total` 16.859, `slots_total` 221.020, `slots_resolved` 219.605,
  `slots_unknown` 1.415, veredito proposto `accept`),
  `vtable_census.jsonl` (16.114 linhas), `vtable_slots.jsonl` (221.020),
  `interface_offsets.jsonl` (18.868 linhas, 519 interfaces distintas).
- Sonda de viabilidade do join: amostra aleatória de 40 sites BLR com
  chamador nomeado em Assembly-CSharp, desassembly do método chamador
  com capstone, detecção do padrão de loop de dispatch de interface
  (`add … lsl #4` + `add … #0x138` + `ldp` antes do `blr`).

## Checks

| # | Check | Resultado |
|---|-------|-----------|
| C1 | Inventário BLR: 83.719 linhas; conjunto de sites idêntico a `shared/blr_sites.jsonl` | PASS |
| C2 | Chamador atribuído: 36.322 nomeados / 47.397 `.eh_frame` / 0 sem atribuição | PASS |
| C3 | BLR em Assembly-CSharp: 6.791; soma de `blr_by_caller_image` = 83.719 | PASS |
| C4 | `implementations: unknown` nos 83.719, sem nenhuma ligação presumida por nome | PASS |
| C5 | Caso HomePlayButton — `OnClick` mdi 21741 vaddr `0x2057f20`, `LoadPlayScene` mdi 21742 vaddr `0x2057fa8`, `.ctor` mdi 21743 vaddr `0x20581ec` (conferidos no índice de métodos) | PASS |
| C6 | Caso HomePlayButton — palavra em `0x2058174` = `0xd63f0100` = `BLR x8`, instrução real | PASS |
| C7 | Caso HomePlayButton — loop de dispatch decodificado por desassembly (`ldrsw x9,[x10]; add x8,x8,x9,lsl #4; add x0,x8,#0x138; ldp x8,x2,[x0]; blr x8`) | PASS |
| C8 | Caso HomePlayButton — GOT slot `0x41c7a98` é de fato o operando de interface: `0x205811c ldr x10,[x10,#0xa98]` com página `0x41c7000`, depois `ldr x1,[x10]` alimenta a comparação do loop | PASS |
| C9 | Caso HomePlayButton — `.rela.dyn` do slot `0x41c7a98` é `R_AARCH64_RELATIVE` com addend `0x42eb4d8` (conferido via `readelf -r`) | PASS |
| C10 | Caso HomePlayButton — addend `0x42eb4d8` dentro do bloco não-token `0x42e55f8..0x42f1da0`; qword no endereço (mapeamento `.data`) = `0x3a880b67b94ccb98`, não um ponteiro decodificável | PASS |
| C11 | Caso HomePlayButton — os outros dois GOT slots (`0x41c7a50` → addend `0x42f2e28`; `0x41aeaa8` → `0x42fa720`) caem fora do bloco | PASS |
| C12 | Mapa `shared/klass_to_type.json`: 16.859 entradas | PASS |
| C13 | Números do censo de vtables citados em notes.md/`result.json` ("13.264 tipos, 198.578 slots, 16.723 interface offsets") | **FAIL** — ver D1 |
| C14 | `unknown_reason` por linha em `blr_inventory.jsonl` ("vtable census absent … not on disk at execution time") | **FAIL (obsoleto)** — ver D2 |

## O pending se sustenta? — análise do join

**Sim, sustenta-se. O que o censo de vtables desbloqueia e o que não desbloqueia:**

- **Desbloqueado (passo 3 do join):** `interface_offsets.jsonl`
  (tipo → interface → offset do slot) + `vtable_slots.jsonl`
  (tipo → slot → método) permitem, **dada** a identidade da interface
  e o índice do método na interface, listar as implementações possíveis
  de um call site: todos os tipos com entrada para aquela interface, com
  o método em `slot = offset + method_index`. São 519 interfaces
  distintas inventariadas. Essa parte agora é possível.
- **Não desbloqueado (passos 1–2, ausentes nos artefatos):** as linhas
  de `blr_inventory.jsonl` não carregam (a) a classificação do BLR,
  (b) a identidade da interface, nem (c) o índice do método. Sem esses
  três campos por site, nenhum join pode ser executado a partir dos
  arquivos entregues — seria preciso presumir por nome, proibido pelo
  acceptance.
- **Sonda (n=40, BLR com chamador nomeado em Assembly-CSharp):** 11/40
  mostram o padrão de loop de dispatch de interface; 29/40 não mostram
  (14 com padrão de load de delegate `#0x18`, 15 sem padrão
  reconhecível — virtual calls, delegate invokes, outros). Ou seja, o
  inventário entregue é um **inventário de BLR**, não um inventário de
  dispatch de interface: ~70% dos sites amostrados nem são dispatch de
  interface. A classificação por site é pré-requisito do join, não
  detalhe.
- **Mesmo após o passo de decodificação, parte fica pending:** sites
  como o HomePlayButton, cujo GOT slot de interface cai no bloco
  não-token (addend dentro de `0x42e55f8..0x42f1da0` com qword não
  decodificável), têm a identidade da interface irrecuperável
  estaticamente por esse caminho — seguem `unknown` com a causa
  documentada. Minha sonda não atribui o GOT slot específico do loop
  (coletei todos os GOT slots do método chamador), então não estimo a
  fração de sites bloqueados pelo bloco; isso só sai do passo por site.

**Prescrição (não executada por mim):** passo de Onda B / fix-up sobre
`blr_inventory.jsonl`, por site: (1) classificar cada BLR (loop de
dispatch de interface vs. invoke de delegate vs. chamada virtual vs.
outro), decodificando o método chamador; (2) nos sites de interface,
recuperar o GOT slot da interface (o carregado no registrador comparado
no loop), resolver seu addend `.rela.dyn` e registrar
`interface_identity` (ou `unknown_non_token_block` quando o addend cair
no bloco) + `method_index` (o deslocamento do slot carregado);
(3) então o join contra `interface_offsets.jsonl` + `vtable_slots.jsonl`
para listar implementações possíveis com proveniência. Só depois desse
passo o filho pode sair de `pending` — parcialmente (sites resolvidos)
ou não (se a maioria ficar bloqueada), conforme o que o passo encontrar.

## Defeitos

### D1 — Números do censo de vtables citados estão obsoletos/errados

- **Evidência:** `notes.md` e o campo `notes` de `result.json` afirmam
  que o censo "apareceu em disco depois (13.264 tipos, 198.578 slots,
  16.723 interface offsets, ainda sem `result.json` do irmão)". O censo
  em disco **agora** é: 16.859 tipos no total (16.114 com vtable),
  221.020 slots, 18.868 linhas de interface offsets, **com**
  `result.json` (veredito proposto `accept`). Nenhum dos três números
  citados (13.264 / 198.578 / 16.723) corresponde a nada no censo
  final — eram uma leitura intermediária/parcial. (O filho CALLGRAPH,
  executado depois, leu os números finais corretos: 16.859 / 221.020.)
- **Fix-up:** corrigir os números em `notes.md` e em `result.json`
  (`notes`) para 16.859 tipos, 221.020 slots, 18.868 interface offsets,
  e registrar que o `result.json` do irmão existe com veredito `accept`.

### D2 — `unknown_reason` por linha ficou obsoleto

- **Evidência:** todas as 83.719 linhas de `blr_inventory.jsonl` trazem
  `"unknown_reason": "vtable census absent (T024/VTABLE/census not on
  disk at execution time)"`. O censo não está mais ausente; o motivo
  atual do `unknown` por site é "interface identity / method index not
  yet decoded per site" (ver prescrição acima).
- **Fix-up:** na re-execução do passo por site, reescrever o
  `unknown_reason` por linha com o motivo corrente; não corrigir
  isoladamente sem o passo (o valor atual ao menos era verdadeiro no
  momento da execução — registrar a obsolescência em notes.md basta por
  ora).

## Observações (não-defeitos)

- A divergência de escopo observada pelo trabalhador (`OnClick` sem
  nenhum BLR; o BLR está em `LoadPlayScene`) está corretamente registrada
  como observação, não como conclusão — confirmada por mim por
  desassembly.
- `homeplaybutton_case.json`: as entradas de `OnClick`/`.ctor` ainda
  citam "vtable census absent" no `unknown_reason` — mesmo caso de D2.
