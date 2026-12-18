# T021/MODULES/codegen-map — notas de execução (trabalhador A, Onda A)

## O que foi verificado

- **Metadata re-lida dos bytes extraídos** (parser próprio, stdlib, layout
  estreito v31): 96 imagens, 16.859 tipos, 120.743 métodos — totais
  reconciliados com o bootstrap. Cada imagem passou nas validações de
  `image_methods()` (owner declarante, token `0x06xxxxxx`, RIDs densos e
  únicos 1..N por imagem); nenhuma falhou.
- **Busca de módulo por imagem** (re-implementação própria de
  `codegen_module()`): **96/96 imagens com candidato estrutural, 0 unknown**.
  Assembly-CSharp bate exatamente com o bootstrap: module_vaddr 66899728,
  name_vaddr 11819010, method_count 36421, method_pointers_vaddr 69730912
  (file_offset do módulo 66866960, derivado mecanicamente).
- **Nenhum módulo compartilhado** entre imagens: 96 `module_vaddr` distintos.
- **4 imagens com 0 métodos** (`UnityEngine.dll`, `UnityEngine.TilemapModule.dll`,
  `UnityEngine.GridModule.dll`, `UnityEngine.SpriteShapeModule.dll`): cada uma
  tem struct de módulo genuína (1 ocorrência do nome, relocação RELATIVE para
  o nome, campo method-count 0, tabela de ponteiros nula). A checagem da tabela
  é vácua para count 0 — registrado como nota em cada entrada, não escondido.

## Adaptação registrada

- `codegen_module()` de `tools/recon_il2cpp.py` (SHA `5b07fad8…`, linhas
  194–209) estendido de candidato único (exige exatamente 1, `ValueError`
  caso contrário) para por-imagem com **unknown explícito com motivo**
  (0 candidatos, >1 candidatos, ou tabela sem mapa único de LOAD).
  Comportamento original preservado para Assembly-CSharp (candidato idêntico).
  Código do repo **não executado nem importado**: re-implementação própria em
  Python stdlib (`work/scripts/build_codegen_map.py`; SHA na proveniência do
  mapa). `bounded_disassembly()` já chamava `codegen_module()` por imagem
  dentro de `run()`, mas `run()` não foi executado — o mapa foi construído
  isoladamente por este script.

## Divergências encontradas

- Nenhuma. Totais, candidato Assembly-CSharp e unicidade dos módulos conferem.

## Pendente

- Nada pendente neste filho. Revisão independente ainda não ocorreu.
- Atenção para o filho 4 (CodeRegistration): o mapa registra candidatos de
  módulo, não a struct CodeRegistration — a reconciliação módulo-vs-registration
  é daquele filho.

## Artefatos

- `module_map.json` — 96 entradas (image_index, image_name, type_count,
  method_count, module_candidate com module/name/method-pointers vaddrs +
  module_file_offset + string lida dos bytes, ou unknown com motivo).
- `result.json` — veredito proposto: **accept**.
