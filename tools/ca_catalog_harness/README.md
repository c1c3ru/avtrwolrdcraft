# Catálogo contextual: verificação host (#197/#219)

`dotnet run --project tools/ca_catalog_harness/CACorpus.csproj` verifica as
classes reais `CACatalog`, `SceneCAInstances`, `CAEligibilityRules`,
`CAMenuPages`, `SceneCAPreview` e `InteriorCatalog` por meio dos JSONs já
versionados, sem arquivos de mídia, APK ou Unity.

- Universo exato: 58 chaves de `InteriorCatalog` e seus 58 arquivos `_ca.json`.
- Catálogo: 974 handlers e 3150 configs; 136 linhas de handlers resolvidos
  nas cenas, preservando nome, tipo e multiplicidade. São linhas, não instâncias.
- Seleção por tipo: 127 linhas adulto, 7 criança, 1 gato e 1 cachorro;
  nenhuma de bebê ou cavalo. As páginas preservam as variantes válidas em
  ordem, sem juntar tipos diferentes; até 7 por humano e 6 por animal.
- Cabana: somente o handler explícito dos chapéus, com as duas prévias
  do adulto; nenhum `sourcedFolders` ou `inferredFolders` é promovido.

O workflow usa um checkout esparso dos JSONs e das fontes C# e não aceita
menos de seis testes. Os números são o contrato da revisão atual: se
novas cenas ou handlers legítimos entrarem, atualizar o contrato com a
respectiva evidência.

`System.Text.Json` com `IncludeFields` é apenas um adaptador de leitura no
host; não prova desserialização de Unity, carregamento ou execução dos clipes,
renderização, toque, transições no esqueleto, interação com objetos, efeitos
no save ou equivalência com o original. O aceite Unity/Android de #197 e
#219 permanece pendente.

Além dos quatro controles de corpus, dois testes comparam o nome normal
gerado pelo C# aos inventários versionados do esqueleto correspondente
(3097 configs dos seis tipos suportados). A exceção de nome bruto
`IcecreamToddler/Crying_Loop` é testada separadamente, sem executar
o fallback de runtime. Os 53 configs de outros tipos ficam fora desse
recorte. Inventários são evidência estática, não prova de carregamento
ou de execução. O CI exige pelo menos seis testes.
