# Cobertura das peças de drops no editor (#203)

A agenda exportada contém 378 IDs distintos. O classificador histórico
`tools/classify_missing_drop_pieces.py` compara IDs ao manifesto adulto de
roupas, não às opções selecionáveis. O resultado de 191 presentes não
significa 191 opções no editor: itens reservados ao look de NPCs também
podem estar nesse manifesto.

A auditoria `tools/drop_editor_audit` compila as classes reais
`AvatarCatalog`, dados gerados de adulto/criança/bebê e paletas. Cruza os
IDs distintos do JSON de drops com o manifesto adulto e as categorias
editáveis declaradas por `AvatarCatalog.IsEditable`. Não altera a agenda,
catálogo, assets, regras de resgate ou saves.

| Classificação estática | IDs |
|---|---:|
| Manifesto adulto e opção de categoria editável adulta | 189 |
| Apenas manifesto adulto | 2 |
| Opção adulta sem manifesto adulto | 0 |
| Ausente do manifesto adulto e das opções adultas | 187 |
| Total de IDs distintos | 378 |

Os dois IDs somente no manifesto são `accessories_body_bags_148` e
`jacket_special_207`. Não promover automaticamente: confirmar a categoria e
a compatibilidade visual primeiro. Nenhum dos IDs da agenda aparece nas
opções editáveis Toddler/Baby. Isso não é uma auditoria de seus manifestos.

[Relatório por ID](../out/recon/drop_editor_coverage.json).
A soma dos quatro grupos adultos é 378; os grupos são disjuntos.
A disponibilidade final no editor também depende de
`AvatarEditorScreen` e `IsItemAvailable` em runtime. Portanto, 189 são
**candidatos estáticos**, não peças visualmente homologadas. Os 187 ausentes
continuam pendentes e não receberam texturas, nomes ou categorias inventadas.

## Reproduzir

```sh
dotnet build tools/drop_editor_audit/Audit.csproj --no-incremental
dotnet tools/drop_editor_audit/bin/Debug/net8.0/Audit.dll --self-test
dotnet tools/drop_editor_audit/bin/Debug/net8.0/Audit.dll \
  client/AvatarWorldClient/Assets/Resources/ClothesDrops/drops.json \
  client/AvatarWorldClient/Assets/Resources/AvatarSpine/clothing-manifest.json \
  > /tmp/drop-editor-coverage.json
diff -u out/recon/drop_editor_coverage.json /tmp/drop-editor-coverage.json
```

Sete controles de lógica (deduplicação e partição, quatro estados, tipo
e vazio) e comparação do relatório real no CI. Local: SDK .NET 10,
alvo temporário net10.0; projeto versionado permanece net8.0. Não houve
execução Unity/Android. Verificar o editor real e os drops no aparelho antes
do aceite.
