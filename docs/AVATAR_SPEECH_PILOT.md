# Seletor de falas offline: piloto do interior (issue #101)

## Contrato deste incremento

1. Dentro de um interior com avatar adulto carregado, **Falas** abre um seletor diferente de **Interações**. Sem avatar adulto, o botão não aparece.
2. As categorias Expressões e Lugares abrem seus grupos e frases. As frases usam o idioma do cliente (PT/EN/ES/ID), com fallback para EN quando houver. A lista permite paginação; ‹ volta um nível e × cancela sem exibir texto.
3. Selecionar uma frase fecha o seletor, toca a animação declarada da frase (`animationName`, ex. `Track_Emojis_Talking/Wave_Talking_Track`) uma vez e volta ao idle do kind ao terminar, e exibe em cima do avatar selecionado pelo interior um balão que acompanha seu movimento e o movimento da câmera. Uma animação ausente no esqueleto carregado não impede a fala: o balão aparece do mesmo jeito, só sem o movimento. O balão não recebe cliques, some após três segundos e é descartado junto com o seletor ao desativar o interior ou quando o avatar fica indisponível.
4. O catálogo do build é um espelho determinístico do export já versionado; não foram criadas frases ou regras para grupos sem dados estáticos.

O botão separado, o visual do piloto e os três segundos são escolhas locais, não medições de paridade com o original. O piloto só atende o avatar adulto controlado pelo jogador (os NPCs do interior são sprites estáticos). A seleção entre personagens, variantes de catálogo e dados dinâmicos de itens/cenas continuam pendentes. A busca local descrita abaixo não inclui favoritos nem recentes.

## Regeneração e validação

```bash
python tools/export_avatar_speech_unity.py out/recon/avatar_speech/character.json \
  client/AvatarWorldClient/Assets/Resources/AvatarSpeech/character.json
PYTHONPATH=tools python -m unittest tools/test_parse_avatar_speech.py tools/test_export_avatar_speech_unity.py -v
```

A suíte Python verifica o espelho de 274 IDs, agrupamentos, idiomas e metadados. No Unity, executar `AvatarSpeechCatalogTests` em EditMode; depois, em Android, abrir mapa → cabin → Falas → Expressões → Cumprimentos, emitir uma frase, conferir que a animação declarada toca uma vez e o avatar volta ao idle, mover avatar/câmera, fechar e reabrir o interior. Repetir com cada idioma, com avatar ausente/não adulto e em uma categoria de várias páginas. Conferir que não ficam menus/balões antigos e que Interações e Voltar continuam funcionais. O teste de aparelho é necessário para aceitar a apresentação e não foi substituído pela verificação de dados.

## Busca local de falas (Meta/Search)

Na tela inicial de **Falas**, **Buscar falas** filtra apenas os textos visíveis no idioma ativo (inclui a tradução de fallback, se usada). A busca não faz chamadas de rede, ignora maiúsculas e acentos, preserva a ordem do catálogo e permite emitir uma frase diretamente dos resultados. Consulta em branco não mostra resultados; ao sair ou reabrir a busca, a consulta não é preservada. Recentes, favoritos e frases dinâmicas de itens/cenas ainda não fazem parte deste incremento. A escolha de filtro não comprova paridade com o original.

No Unity, `AvatarSpeechCatalogTests` também cobre busca localizada, fallback e ausência de resultados. No aparelho, verificar **Falas → Buscar falas**, teclado, consulta `ola` em PT, seleção de resultado, voltar e reabrir sem consulta anterior, e paginação para termos com muitos resultados.

## Regressão automática do corpus (#101, 29/12/2026)

O workflow `Speech catalog (host)` executa os oito testes Python existentes
de parsing/exportação, inclusive a comparação integral do TextAsset com o
catálogo recuperado, e três testes C# novos em `tools/speech_catalog_harness`.
O harness compila `AvatarSpeechCatalog.cs` e `Loc.cs` reais, sem Unity,
lendo o recurso versionado via System.Text.Json (não é prova do JsonUtility).

- 274 IDs distintos em 10 grupos; comparação dos campos de texto para PT,
  EN, ES e ID (1.096 combinações).
- Cada texto do corpus encontra a própria frase; caixa alta e espaços
  periféricos preservam todos os resultados e sua ordem. Nenhum resultado
  é inventado quando a consulta está vazia ou não encontra texto.
- Rótulos de cada grupo/categoria presentes nos quatro idiomas; controles
  sintéticos para acentos, fallback, grupos/entradas nulos e consulta vazia.

```bash
PYTHONPATH=tools python3 -B -m unittest test_parse_avatar_speech test_export_avatar_speech_unity
dotnet build tools/speech_catalog_harness/SpeechCatalog.csproj --no-incremental --nologo -v q
dotnet tools/speech_catalog_harness/bin/Debug/net8.0/SpeechCatalog.dll
```

Não foram alterados catálogos, código Unity nem testes EditMode existentes.
Não implica aceite de renderização, toque, teclado, balão, animação,
avatar alvo, troca de cena ou Android. A issue #101 continua aberta.
