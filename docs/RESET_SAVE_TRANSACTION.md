# Reinicialização de progresso local: proteger os saves (#227/#109)

O fluxo anterior da Home, após as duas confirmações de reset, primeiro
apagava o primário e `.previous`, depois reinicializava o estado vivo e
tentava gravá-lo. Uma falha na criação do temporário ou na publicação
podia deixar a tela de erro com o jogo já reiniciado e sem o save ativo.

## Contrato do cliente

- Gerar o JSON de um novo `PlayerState` e escrever o temporário antes de
  tocar nas versões confirmadas.
- Retirar `.previous` por rename para um nome único `.previous.reset-*`,
  sem apagar o conteúdo antes de confirmar a substituição.
- Publicar o primário com `File.Replace` (gravando o anterior em
  `.before-reset`) ou `File.Move` se não houver primário. Só depois
  reiniciar a instância de `PlayerState` em memória na Home, mantendo a
  referência do estado e o tratamento de erro existente.
- Se a publicação falhar, tentar recolocar `.previous` e propagar o erro.
  Se a própria recuperação falhar, preservar a cópia retirada e informar
  o caminho na exceção. Uma falha de limpeza depois da confirmação não
  invalida o reset já publicado.
- Ao concluir, o backup manual `.before-reset` não é candidato de
  recuperação automática. A geração nova não recupera saldo, resgates
  ou ledger da geração antiga. O método antigo `ResetToNew` mantém seu
  contrato de apagar, mas a Home usa a operação conjunta.

Não há mudança de formato, saldo inicial, preço, duas confirmações,
preferências, login/cloud ou regras de recuperação de saves comuns.

## Evidências

Cinco regressões adicionais em `SaveEconomyIntegrityTests` (saves
descartáveis, classe SaveStore real). O teste de escrita usa um diretório
no caminho `.tmp`; o de publicação bloqueia `.before-reset`; outro
bloqueia o destino quando só existe um backup órfão. Os dois sucessos
verificam a cópia manual, a ausência de recuperação antiga após corrupção
e o caso sem primário. Com o comportamento antigo extraído sem alteração,
8/10 (dois testes de perda de arquivo falharam); após a correção, 10/10.
Harness geral 71/71 e Python 67/67, 11/11 e 9/9. Builds locais SDK10
retarget temporário, sem erros/avisos; CI continua net8 e exige pelo menos dez testes. Ao consolidar o
PR #328, que acrescenta três casos de drop, o mínimo combinado deve ser
13; os limites do workflow terão de ser conciliados.

O adaptador System.Text.Json não valida `JsonUtility.FromJsonOverwrite`
ou a UI Unity. Testar o reset com um save descartável no Unity/Android,
inclusive a mensagem de falha e a preservação do progresso em memória.
Não é uma transação durável de múltiplos arquivos: interrupção abrupta
entre rename e troca pode deixar `.previous.reset-*` ignorado pela
recuperação automática; falha durante rollback também pode exigir
recuperação manual. Uma falha parcial na escrita do temporário inicial
pode deixar o .tmp, que não é candidato de recuperação. Não há evidência sobre perda de energia, escrita
concorrente, durabilidade do dispositivo ou falhas do filesystem.
