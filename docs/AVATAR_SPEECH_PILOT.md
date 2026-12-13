# Seletor de falas offline: piloto do interior (issue #101)

## Contrato deste incremento

1. Dentro de um interior com avatar adulto carregado, **Falas** abre um seletor diferente de **Interações**. Sem avatar adulto, o botão não aparece.
2. As categorias Expressões e Lugares abrem seus grupos e frases. As frases usam o idioma do cliente (PT/EN/ES/ID), com fallback para EN quando houver. A lista permite paginação; ‹ volta um nível e × cancela sem exibir texto.
3. Selecionar uma frase fecha o seletor, toca a animação declarada da frase (`animationName`, ex. `Track_Emojis_Talking/Wave_Talking_Track`) uma vez e volta ao idle do kind ao terminar, e exibe em cima do avatar selecionado pelo interior um balão que acompanha seu movimento e o movimento da câmera. Uma animação ausente no esqueleto carregado não impede a fala: o balão aparece do mesmo jeito, só sem o movimento. O balão não recebe cliques, some após três segundos e é descartado junto com o seletor ao desativar o interior ou quando o avatar fica indisponível.
4. O catálogo do build é um espelho determinístico do export já versionado; não foram criadas frases ou regras para grupos sem dados estáticos.

O botão separado, o visual do piloto e os três segundos são escolhas locais, não medições de paridade com o original. O piloto só atende o avatar adulto controlado pelo jogador (os NPCs do interior são sprites estáticos). A seleção entre personagens, variantes de catálogo e dados dinâmicos Meta/Item/Scene continuam pendentes.

## Regeneração e validação

```bash
python tools/export_avatar_speech_unity.py out/recon/avatar_speech/character.json \
  client/AvatarWorldClient/Assets/Resources/AvatarSpeech/character.json
PYTHONPATH=tools python -m unittest tools/test_parse_avatar_speech.py tools/test_export_avatar_speech_unity.py -v
```

A suíte Python verifica o espelho de 274 IDs, agrupamentos, idiomas e metadados. No Unity, executar `AvatarSpeechCatalogTests` em EditMode; depois, em Android, abrir mapa → cabin → Falas → Expressões → Cumprimentos, emitir uma frase, conferir que a animação declarada toca uma vez e o avatar volta ao idle, mover avatar/câmera, fechar e reabrir o interior. Repetir com cada idioma, com avatar ausente/não adulto e em uma categoria de várias páginas. Conferir que não ficam menus/balões antigos e que Interações e Voltar continuam funcionais. O teste de aparelho é necessário para aceitar a apresentação e não foi substituído pela verificação de dados.
