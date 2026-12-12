# Aceite do piloto cabin (#99)

Base inspecionada: `08a0ac618759640ca75206af3126394ef7ec32ee`.
O nível exportado é 15, o enum `LevelType` é 7 e a chave do interior é
`cabin`. Esses três identificadores não são intercambiáveis.

## Rota pelos controles do jogo

1. Em **cada** app, abra a Home e toque em **Play**. Aguarde o mapa.
2. No mapa, localize a cabana da região Z2. No cliente, é o alvo
   `Cabin_Z2B5` (centro em aproximadamente 99,30 × 2,31 nas coordenadas
   do mundo, não pixels). Não toque em cenários alternativos por engano.
3. Toque no prédio, aguarde o carregamento e confirme a entrada em
   `cabin` (`Level_Cabin_Z2B5L1` no original). Volte e confirme que o mapa
   reaparece; no cliente, a expectativa é retornar na mesma posição.
4. Grave uma captura da Home, do mapa, da entrada e do retorno em cada app.
   Registre versão, aparelho, resolução e eventuais diferenças. Não altere
   dados salvos, assinatura, instalação ou preferências do original.

No cliente, a rota foi conferida em `Assets/Resources/WorldSlice/world.json`
(`Cabin_Z2B5`, `defaultLevel=7`), `InteriorCatalog.TryGetKey(7)`
(`cabin`), `WorldMapRuntime.OnTap` e `HomeBootstrap.OpenInterior`.
No original, `reports/recon/deeplink_map_1.230.json` confirma a chave interna,
e o [handoff do Home](RECON_HOME_PLAY_HANDOFF.md) só contém observação em
aparelho até **Home → Play → mapa** (1.227); não comprova abertura externa
nem entrada na cabana.

## Deep link externo: ainda não observado

A chave interna `cabin` não fornece esquema, host ou URL. Em aparelho de teste
com o original 1.230, inspecione os filtros exportados do manifesto do pacote
instalado. Se identificar uma URI documentada ou sustentada pelos filtros e
contrato, faça o teste de abertura pelo Android e confira a **cena final**;
resolver uma Activity não basta. Use o procedimento do
[Android Developers](https://developer.android.com/training/app-links/create-deeplinks#testing-filters).
Se não houver rota externa aplicável, documente a evidência e execute a rota
por toques acima. Não injete chaves nem escreva nas preferências do app.

## TDD e limite de tentativas

A varredura antiga aumentava `attempts` mesmo sem tentativa de correção.
O contador anterior do piloto mostrava seis varreduras por dimensão; isso
não comprova seis tentativas de TDD. O novo harness preserva esse número
como `legacy_scan_count` na primeira gravação da dimensão.

1. Meça sem alterar o checkpoint:
   `python3 tools/parity_scenarios.py cabin --no-write`.
2. Torne o desvio reproduzível com teste vermelho, mude uma coisa e valide
   de novo. Registre apenas a tentativa real da dimensão pertinente:

   ```bash
   python3 tools/parity_scenarios.py cabin --record-attempt D4 \
     --failure 'Qual teste falhou e como reproduzir' \
     --approach 'Qual foi a única mudança deste ciclo' \
     --evidence 'Referência ao teste, log ou commit'
   ```

3. A medição normal atualiza o estado L1 sem gastar tentativas; duplicatas
   e a sexta tentativa da mesma dimensão são recusadas. Ao atingir cinco,
   pare e registre o erro e duas hipóteses antes de uma nova abordagem.
   Um registro de tentativa não certifica a dimensão.

**Medição L1 nesta revisão:** D1 verde; D4 vermelho, com 90 de 134 itens
contratuais testáveis, 44 ausentes e nenhum extra; D2, D3, D5 e D6
desconhecidas. Os 134 são o denominador testável da medição atual, não o
inventário bruto de 135 citado no plano histórico. O modo somente leitura
preservou o hash do checkpoint. As suítes de contrato, exportação e paridade
passaram, mas não executam o Unity.

## Antes de fechar a #99

Anexe a evidência do Android 1.230 para a decisão sobre deep link, ou a
evidência da indisponibilidade e a rota permitida executada. O roteiro e o
instrumento do loop estão disponíveis, mas evidência estática não substitui
o teste do fluxo. A correção dos 44 itens continua no escopo funcional da
#104; não foi aprovada por este documento.
