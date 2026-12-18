# T021/METADATA/incompatible-fail — notas de execução (Trabalhador E)

**Veredito proposto: accept-partial.** 21/21 fixtures rejeitadas (0 aceitas);
controle positivo reproduz o bootstrap exatamente. Parcial porque o validador
testado é uma re-implementação independente, não o código do repo (restrição
dura: nenhum código do repo pode ser executado localmente), e há 3 achados
que escapam parcial ou totalmente do contrato fail-closed ValueError-only do
repo (ver "Divergências").

## O que foi feito

- Re-implementação própria em Python stdlib (`metadata_validator.py`,
  SHA `a5096942…f36418`): classe `Metadata` + `string()` + `image_methods()`
  reproduzindo fielmente `tools/recon_il2cpp.py` (lido só como referência,
  SHA `5b07fad8…2a0bb73`, nunca executado): mesmos layouts de struct,
  mesmas posições de cabeçalho (strings 24/stride 1, methods 48/36,
  types 160/88, images 168/40), mesmas mensagens de erro, mesma ordem de
  checagem. Segunda palavra do par do cabeçalho = tamanho da região em
  bytes (filho 6).
- 21 fixtures em `fixtures/`, todas derivadas da metadata extraída
  (16.072.324 B, SHA `1ea14cf5…467bc6`, verificado em runtime antes de usar;
  libil2cpp.so `b63661fa…1643d728` verificado, não usado). Cada fixture tem
  SHA-256 registrado em `fail_closed_report.json`; `run_incompatible_fail.py`
  as regenera deterministicamente.
- Controle positivo: metadata intacta aceita — tabelas 2305256/120743/16859/96,
  96 imagens, 120.743 métodos no total, 36.421 em Assembly-CSharp — idêntico
  ao bootstrap e ao filho 6.
- Patch proposto (`self_test_patch.diff`, +76/−2, aplica limpo com `patch -p1`
  e compila; gerado por `make_self_test_patch.py`): estende `self_test()` em
  `tools/recon_il2cpp.py` com 17 novos guards `rejects()` + 2 casos
  não-ValueError registrados explicitamente. **Patch NÃO aplicado** — é
  proposta, por code_write_policy.

## Divergências (3 — registradas, não escondidas)

1. `truncated-4-bytes.dat`: rejeitado com `struct.error` ("unpack_from
   requires a buffer of at least 8 bytes…"), não ValueError. Escapa do
   contrato do `rejects()` do repo, que só captura ValueError.
2. `invalid-utf8-string.dat`: rejeitado com `UnicodeDecodeError` (byte 0xff
   no nome do tipo 0). Mesmo escape do contrato ValueError-only.
3. `methods-size-minus-one-row.dat` (tabela de métodos com uma linha a menos):
   o estágio Assembly-CSharp-only **aceita** (36.421 métodos); só a varredura
   completa das 96 imagens rejeita (`__Generated`: "type methods exceed
   metadata method table" — tipo 16856, method_start 120742, count 1).
   Quem chamar só `image_methods("Assembly-CSharp.dll")` aceita essa fixture
   incompatível; o `run()` do repo varre todas as imagens e a rejeitaria. O
   guard correspondente no patch usa a imagem `__Generated` diretamente.

## Pendências

- O validador do repo em si (`tools/recon_il2cpp.py` Metadata + self_test())
  segue **não testado** por esta restrição. Quando a execução for permitida:
  aplicar `self_test_patch.diff` e rodar `self_test()` contra o par real.
- Endurecer o contrato fail-closed no repo (capturar `struct.error` /
  `UnicodeDecodeError` em `Metadata`, ou documentar que escapam) é correção
  separada, fora deste filho.

## Arquivos produzidos

- `result.json`, `fail_closed_report.json` (21 casos com erro exato cada)
- `metadata_validator.py`, `run_incompatible_fail.py`, `make_self_test_patch.py`
- `self_test_patch.diff` (proposta, não aplicada)
- `fixtures/` (21 arquivos)
- `notes.md` (este arquivo)
