# Celular offline (#100)

O componente compartilhado aparece no canto inferior esquerdo dos interiores.
`Celular → Apps offline → Contatos` lista somente os IDs de avatares do
manifesto `<cena>_npcs.json` daquela instância. Os IDs preservam a ordem de
origem, sem duplicatas; não são nomes ou contatos reais. Há paginação de sete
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
