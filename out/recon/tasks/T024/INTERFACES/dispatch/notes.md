# T024/INTERFACES/dispatch — notas

- **Veredito proposto: `pending` (bloqueado).** O acceptance exige, por interface
  call site, o conjunto de implementações possíveis com proveniência do censo de
  vtables (filho `T024/VTABLE/census`) + metadata. No momento desta execução o
  diretório de trabalho do filho 1 estava **vazio** (nenhum `result.json`, nenhum
  censo em disco) — verificado por listagem antes de rodar. O censo **apareceu em
  disco depois** (13.264 tipos, 198.578 slots, 16.723 interface offsets, ainda sem
  `result.json` do irmão), mas a resolução do caso HomePlayButton foi verificada por
  item e a causa do unknown foi **confirmada localmente, não apenas herdada** (ver
  abaixo). Nenhuma implementação foi listada: listar por nome seria presumir ligação
  por nome, proibido pelo acceptance.
- **Máximo executável entregue:**
  1. **Inventário de call sites indiretos:** 83.719 `BLR` (`blr_inventory.jsonl`),
     todos com chamador atribuído — 36.322 em métodos nomeados (6.791 em
     Assembly-CSharp) e 47.397 em funções `.eh_frame` sem método nos metadados
     (o mesmo fenômeno do filho de reflexão: corpos de instanciação genérica /
     código gerado fora do índice de 110.407 métodos com vaddr). 0 sem atribuição.
     Cada site fica com `implementations: unknown` e o motivo exato.
  2. **Caso HomePlayButton verificado por item** (`homeplaybutton_case.json`):
     `Game.Home.HomePlayButton` tem 3 métodos com vaddr (`OnClick` 0x2057f20,
     `LoadPlayScene` 0x2057fa8, `.ctor` 0x20581ec). `OnClick` contém **0 BLR**;
     `LoadPlayScene` contém **1 BLR** (`0x2058174`, `x8`); `.ctor` 0 BLR.
     Veredito do caso: `unknown`, causa documentada na definição — despacho
     inferido apenas na prova anterior; slots no bloco não-token de 6.390 entradas;
     censo de vtables ausente. O BLR em `LoadPlayScene` é o site concreto a resolver
     quando o censo existir (não se afirma que seja o dispatch de interface).
- **Causa do unknown VERIFICADA localmente (não herdada):** o `BLR` em `0x2058174`
  é o fim de um loop de dispatch de interface decodificado por desassembly
  (`ldr x8,[x8,#0xb8]` → loop sobre `interfaceOffsets` comparando com a interface do
  GOT → `add x8,x8,x9,lsl #4; add x0,x8,#0x138; ldp x8,x2,[x0]; blr x8` — método de
  índice 0 da interface). A interface vem do GOT slot `0x41c7a98`; a entrada
  `.rela.dyn` desse slot é `R_AARCH64_RELATIVE` com addend **`0x42eb4d8`** — dentro do
  bloco não-token `0x42e55f8..0x42f1da0` — e o qword no arquivo nesse endereço é
  `0x3a880b67b94ccb98`, não um ponteiro decodificável. A identidade da interface é
  irrecuperável estaticamente por este caminho. (Os outros dois GOT slots do método,
  `0x41c7a50`/`0x41aeaa8`, resolvem para `0x42f2e28`/`0x42fa720`, fora do bloco.)
- **Artefato lateral:** mapa `klass → type_index` com 16.859 entradas
  (`shared/klass_to_type.json`), construído a partir dos addends de relocação da
  tabela runtime `types` em `0x410CB80` — reutilizável na Onda B para identificar
  classes por endereço de `Il2CppClass`.
- **Divergência de escopo observada:** o `OnClick` sem nenhum BLR sugere que o
  dispatch documentado como "HomePlayButton" pode viver em `LoadPlayScene` (onde há
  o BLR) ou via chamada direta — a confirmar com o censo, não a presumir aqui.
- **Dependências:** `T024/vtable_inventory_missing` (bloqueador direto),
  `T024/non_token_block_6390`, `T024/t022_inventory_incomplete`,
  `T024/t023_unreconciled`, `T024/runtime_validation_absent`.
