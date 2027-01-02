# Celular offline (#100)

O componente compartilhado aparece no canto inferior esquerdo dos interiores.
`Celular → Apps offline → Contatos` lista os IDs de avatares com
`onPhone=true` na fonte de cada cena, por meio do catálogo gerado
`Resources/Interiors/phone_contacts.json`. Os IDs preservam a ordem de
origem, sem duplicatas por cena; não são nomes ou contatos reais. Há paginação de sete
itens, tela vazia e rótulos em PT/EN/ES/ID. Voltar fecha Contatos e retorna à
lista de apps; Fechar retorna ao interior. O painel intercepta toques do mundo e
fecha ao desativar a instância, sem gravar save, ler conta, acessar rede
ou solicitar permissão de contatos do Android.

## Decisão de escopo e proveniência

A [classificação versionada](../out/recon/phone_apps_classification.json)
sustenta **Apps** como o próprio launcher (não um aplicativo separado) e
**Contacts** como leitura da cena. Não há equivalência visual com o original
neste piloto. O protótipo anterior em branch local não estava disponível no
remoto consultado; não se sobrescreveu a branch principal.

- Delivery, StoreWidget, conta e pagamentos são externos ao escopo offline.
- Achievements tem evidência parcial apenas para `Achievements/BuildHunts`.
  Vehicles é parcial para veículos sem compra. Não liberar esses apps sem
  dados locais e contratos verificáveis.
- Camera e BWYW permanecem desconhecidos. Não apresentar atalhos que não
  funcionam offline nem exibir informação inventada como conteúdo real.

### Avaliação de acoplamento à nuvem (#191)

A [varredura estática](../out/recon/phone_apps_cloud_coupling.json) confirma, por
ausência/presença do tipo `AWACloud*` (`PWC.Achievements.AWACloudBridge` e as
três respostas `AWACloudClaimResponse`/`AWACloudGuidsListResponse`/
`AWACloudWorthResponse`), uma distinção que a classificação original ainda não
separava:

- **Vehicles**: 0/10 arquivos de `PWC.LevelPhone.VehicleApp`/`VehicleContent`/
  `VehiclePage` referenciam `AWACloud*`. O único gate é local
  (`VehicleData.requiresPurchase` + `InventoryFlagType`); não há serviço de
  nuvem equivalente a reivindicar. Veículos sem compra permanecem candidatos
  diretos ao celular offline.
- **Achievements/BuildHunts**: 0/12 arquivos de `PWC.LevelPhone.AchievementsApp`
  referenciam `AWACloud*` — **exibir** hunts locais já resolvidos (via
  `PWC.PersistentData.PWCSecretsToAchievementsManager`, também sem referência a
  `AWACloud*`) é viável offline. Mas **reivindicar** a recompensa em moedas não:
  isso passa só por `PWC.Achievements.AWAManager.ClaimAchievements`/
  `GetAchievementsWorth`, que trocam `AWACloudClaimResponse`/
  `AWACloudWorthResponse` com `AWACloudBridge` — reproduzir esse service de
  nuvem está fora do escopo deste projeto offline.
- Isso não investiga Camera/BWYW (fora do escopo desta varredura; seguem
  "desconhecido", exigindo teste no aparelho antes de qualquer liberação).

## Contatos independentes da aparência (#191, #203)

A implementação anterior passava os IDs de `_npcs.json` (manifestos de aparência)
ao celular. Isso omitia os avatares da cena `office_build_t1s3_1`, pois
seu manifesto de aparência ainda não existe, embora a fonte tenha seis
IDs válidos com `onPhone=true`. A evidência para o flag está em
[RECON_INTERIOR_NPCS.md](RECON_INTERIOR_NPCS.md): o mapa de avatares
padrão é a fonte de contatos, não a captura de looks.

`python3 tools/export_phone_contacts.py` gera o catálogo exclusivamente
de `out/recon/interior_npcs.json` e das chaves do `InteriorCatalog.cs`.
58 cenas, 395 registros com flag verdadeiro, 394 pares únicos (cena, ID);
uma duplicata local removida, ordem preservada. A cabana mantém 2 IDs,
padaria 8; o escritório `office_build_t1s3_1` tem agora seis candidatos
de contato, e `office_build_t1s3` continua vazio. Ausência de fonte,
flag não booleano ou ID inválido impede regeneração; a chave de cena
é a identidade de seleção. Em runtime, erro de leitura, catálogo ausente ou chave ambígua não usa
looks de outra cena: lista vazia. IDs inválidos na lista são ignorados
pela sessão.

Quatro testes Python verificam geração e dados versionados, três testes
C# executam a seleção e o celular real engine-free, incluindo o escritório.
Não há acesso a contatos do Android, rede, save, novos nomes ou novas
aparências. O host local usou SDK .NET 10 em alvo temporário; a CI roda
net8.0. A desserialização Unity, os gestos e a interface precisam de
EditMode/PlayMode e Android: compare cabana, padaria, ambos escritórios,
troca de cena e modo avião. Nenhum novo APK foi gerado aqui.

## Validação de aceite em Unity/Android

1. Execute `OfflinePhoneSessionTests` no EditMode. A lógica foi exercitada
   também fora do Unity; isso não comprova renderização ou gestos no aparelho.
2. No Android em modo avião, siga Home → mapa → cabana → Celular → Contatos.
   O manifesto de referência da base lista os avatares 100003 e 100004.
   Volte à lista e feche; confirme que não houve arraste, movimento ou toque
   no mapa por baixo do painel.
3. Repita na padaria: oito IDs locais, última página com um contato e
   nenhuma entrada da cabana. Teste fechar, voltar, reabrir e trocar de cena.
   Em escritório com manifesto vazio, confira a mensagem e os botões de
   paginação desativados.
4. Em um interior ocioso, compare o estado salvo antes e depois de interagir
   apenas com o celular. Teste país/idioma, proporção da tela e funcionamento
   sem dados móveis. Publique evidência com revisão, aparelho e passos.

## Cobertura contínua da lógica do celular (#191)

Os seis testes EditMode existentes de `OfflinePhoneSessionTests` não estavam
incluídos no harness C# obrigatório do host. Agora são compilados sem alteração
junto com `OfflinePhoneSession.cs` e a localização real. Exercitam isolamento
por cena, IDs únicos, paginação, estado vazio, navegação, bloqueio de apps não
suportados e presença dos rótulos. A verificação de rótulos admite o fallback
existente de localização e não certifica a qualidade de cada tradução.

O shim mínimo ganhou somente as quatro APIs necessárias, com controles que
rejeitam booleano incorreto, coleção não vazia/nula, igualdade indevida e
sequências com ordem ou tamanho divergente. A igualdade do shim é por objeto
e sequência ordenada homogênea, não uma implementação completa do NUnit.
Nenhum teste Unity existente foi alterado.

Baseline: 55 testes C#; ao incluir a suíte, compilação reprovou pelas quatro
APIs ausentes; após implementá-las: 65/65 (seis testes de celular mais quatro
controles do shim), build sem avisos/erros. Validação local com SDK .NET 10
em alvo temporário net10.0; o projeto versionado permanece net8.0 para a CI.
Fila Python 67/67 e governança 11/11. A execução host não confirma gestos,
isolamento do save em runtime, renderização, áudio, layout ou Android.
Nenhum novo app foi liberado; a validação em modo avião continua pendente.

### Limite do ID e integração fonte → sessão (#191, 02/01/2027)

O exportador Python aceitava inteiros positivos arbitrariamente grandes,
mas `ScenePhoneContacts.ids` é um `int[]` C#. Um ID acima de
2.147.483.647 podia passar na exportação e gerar um catálogo que o
adaptador JSON .NET não consegue desserializar. A validação limita cada
ID a 1–2.147.483.647, inclusive quando `onPhone=false`, preservando a
regra anterior de validar todos os registros antes de filtrar. O valor
máximo continua válido; não há truncamento nem substituição. RED: três
subcasos acima do limite falharam; GREEN: 5/5 testes Python.

O harness dedicado agora lê a fonte e o catálogo gerado versionados,
desserializa o DTO C# real via System.Text.Json, e percorre todas as
páginas e retorno/reabertura das sessões. Na base
`21ded50d73490158ae1442e6ac7703b703f5fab1`, 58 cenas e 394 contatos
foram conferidos por sequência e página. O teste adicional de limite
confirma aceitação de Int32.MaxValue e rejeição de overflow no adaptador.
Em uma cópia descartável, remover o oitavo contato da padaria causou
4/5 (falha da comparação de corpus); arquivos intactos: 5/5. O workflow
agora exige pelo menos cinco testes Python e cinco C#, com pipefail.

Escopo estático/host; não comprova JsonUtility, layout, modo avião,
toque, isolamento em Unity ou novos apps. Fonte real, catálogo
versionado, UI e estado salvo não foram alterados.
