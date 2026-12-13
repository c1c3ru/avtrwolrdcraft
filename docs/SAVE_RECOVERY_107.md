# #107: recuperar um save local corrompido

## Contrato

- Um save válido continua sendo a fonte preferida. O arquivo temporário
  não é considerado progresso confirmado.
- Ao substituir um save, a mesma operação de troca atômica mantém em
  `.previous` a versão substituída. Uma versão anterior só é carregada
  quando o primário existe mas seu JSON ou seus saldos são inválidos.
- Antes de restaurar, guardar o primário em `.corrupt`. Restaurar o JSON
  anterior inteiro, de forma atômica, sem substituir esse backup com os
  dados danificados. Saldo, inventário, ledger e progresso voltam juntos
  para o mesmo ponto; não há replay nem fusão parcial. Pode-se perder a
  gravação mais recente.
- Se nenhum save for legível, mantém-se o fallback existente de iniciar
  estado novo sem apagar os dados corrompidos. Erro de acesso/IO não é
  interpretado como corrupção. Reset continua guardando `.before-reset`,
  mas elimina o candidato de recuperação e não o restaura automaticamente.
- Formato JSON, migração de aparência, regras de preços e resgates não mudam.

## Evidência e limites

Cinco cenários novos em `SaveStoreTests`: recuperação da transação inteira,
duas versões corrompidas, prioridade do primário, reset e backup órfão.
Executados junto com `SaveStoreResetTests` e `EconomyLogicTests` no .NET 8
no Linux, com as classes reais e um adaptador de `JsonUtility`
(System.Text.Json), apenas para testar persistência e lógica fora do Unity.
Antes da correção, 3 dos 30 testes falharam; depois, **30/30 passaram**.
A semântica de serialização e troca de arquivos no Unity/Android ainda
precisa de teste EditMode e de reprodução em aparelho, sem usar o save
pessoal. Testar gravação dupla, corrupção controlada, reentrada e reset.

**Reflexion:** manter um backup não basta. Se a rotina de restauração
substituir o backup pela versão corrompida, a próxima falha devolve
progresso inicial. A restauração não rotaciona o backup.
