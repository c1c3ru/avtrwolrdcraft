# Captura dos acessórios de NPC (#105)

**Escopo:** usar no sprite do NPC os acessórios já presentes no look exportado,
sem mudar a aparência em memória do jogador ou o formato do save. Não inclui
movimentação, posição, animação inicial, pets, veículos ou peças de drop novas.

**Diagnóstico:** `InteriorRuntime.ToAppearance` já lia `extras` com ID e tinta.
`CaptureLook` copiava os campos para o avatar renderizador, mas a cópia manual
não incluía `Extras`. Assim, o compositor só via os campos básicos. A captura
agora entrega o look diretamente ao compositor, que liga os anexos de extras
em slots vazios e ignora IDs vazios ou ausentes. Em `finally`, restaura a skin
do avatar, transform e alvo de renderização anterior; não altera o estado nem
toca no save. `Clone`/histórico do editor continuam sem extras temporários.

**Auditoria no baseline** `d59ef7f328ce14f9b4859e6ff38aa6c68371ab41`:
57 interiores exportados, 382 entradas de NPC, 358 com extras. As 960
referências dos extras (286 IDs únicos) têm peças no manifesto; os 493
caminhos de textura referenciados estão no Git. Presença de arquivo não
comprova renderização. Drops: 191 de 378 IDs estão no manifesto de roupas;
os 187 restantes não foram adicionados nem validados no editor.

```sh
PYTHONPATH=tools python -m unittest test_avatar_kind_look test_build_npc_looks \
  test_merge_kind_npcs test_classify_missing_drop_pieces
```

Os 26 testes Python passaram. Os dois arquivos C# alterados passaram na
análise sintática Roslyn com `UNITY_EDITOR`. Unity e dispositivo não foram
executados.

**Aceite ainda pendente no Unity:** rodar `InteriorNpcPlayTests`, incluindo o
novo teste do NPC 100004 (meias e bolsa da cabana). O teste compara capturas
com e sem extras, exige imagens não vazias e confirma que nenhuma muda o
estado do jogador. Conferir visualmente no Android o NPC 100004 e um NPC sem
extras, o avatar do jogador antes/depois de trocar de cena, o custo de memória
em cenas cheias e os capturadores Baby/Toddler já implementados.

**Reflexion:** contar IDs válidos na exportação não garante que eles chegam ao
compositor. Testar a captura, além da conversão do JSON, cobre o ponto onde os
extras se perdiam. Não usar essa correção como evidência de paridade de
animação, posicionamento, movimento ou persistência.
