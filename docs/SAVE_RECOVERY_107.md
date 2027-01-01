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

## Integridade de resgates e transações (#227)

Um JSON legível não garante que o estado econômico seja utilizável.
Antes, listas nulas, contagens negativas ou duplicadas e registros sem
identidade passavam pelo `Decode` desde que os saldos fossem positivos.
Isso podia provocar exceção em acesso ao histórico ou ignorar limites de
resgate. Agora a mesma validação protege leitura e escrita: saldos não
negativos, listas Claims/Ledger presentes, cada resgate com ItemGuid não
vazio, contagem não negativa e ID único, cada transação não nula com
TransactionId não vazio. Não recalcula saldos/ledger nem altera dados válidos.
Não valida replay, unicidade de ID de transação, ou semântica de deltas.

Se o primário falha nessa validação, usa a política existente de recuperar
a versão anterior inteira, preservando `.corrupt` e `.previous`. Uma
tentativa de gravar estado inválido é recusada antes de tocar arquivos.
Saves legados sem os campos de coleções continuam usando inicializadores
(contrato de [JsonUtility.FromJson no Unity 6](https://docs.unity3d.com/6000.0/Documentation/ScriptReference/JsonUtility.FromJson.html)).
A semântica de JSON explícito nulo no Unity real ainda requer EditMode.

Cinco testes novos em `SaveEconomyIntegrityTests` cobrem recuperação de
resgates/ledger inválidos, recusa de gravação, legado e roundtrip. RED:
2 passaram e 3 falharam; GREEN: 5/5, arquivos temporários descartáveis,
SDK .NET 10 com alvo local temporário; os 16 testes anteriores de
`SaveStoreTests` também passaram em harness temporário separado com
adaptador de serialização e expectativas de aviso. A CI usa net8.0 e um adaptador
System.Text.Json. O adaptador não implementa reset-overwrite nem prova
serialização Unity, durabilidade de disco, concorrência ou execução no
Android. Validar com save descartável, nunca o save pessoal.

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

## #227: proteger transações antes de persistir

A loja offline deve preservar saldo, fidelidade, contagem de resgates e
ledger quando a geração do ID de transação falha. Obter o ID antes da
mutação corrige os caminhos de compra e ganho de moedas. Compras que
excederiam `int.MaxValue` de fidelidade ou resgates retornam
`NotAvailable`; ganho de moedas que excederia o saldo máximo lança
`OverflowException` antes da mudança. Alcançar exatamente o limite
continua permitido. Não há alteração de preços, resgates, moeda real,
formato do save ou regra de passe.

Seis testes novos de lógica pura em `LocalStoreAtomicityTests` entram no
harness host. No baseline: 56 passaram, 5 falharam; após a correção: 61
passaram, 0 falharam, build sem avisos/erros (.NET 10 em alvo local
net10.0; projeto versionado continua net8.0). O CI executa o projeto
net8.0. Isso valida exceções esperadas e limites aritméticos, não
concorrência, falhas de alocação, durabilidade do arquivo, serialização
Unity ou execução em Android. Não utilizar save pessoal.

## #227: vestir um drop sem deixar alteração não salva

Antes, `HomeActions.WearDrop` mudava a aparência diretamente antes de
`SaveStore.Save`. Se a escrita falhasse, a Home mostrava o erro, mas o
avatar permanecia alterado em memória e uma gravação posterior podia
confirmar silenciosamente a operação recusada.

`ClothesDrops.WearAndSave` prepara a aparência numa cópia, mantém a regra
existente (primeira peça compatível por categoria) e usa a mesma seleção
para a lista de drops e para vestir. Uma gravação bem-sucedida mantém a
nova aparência; uma exceção restaura a referência original e propaga o
erro para o tratamento já existente da Home. Nenhuma peça compatível:
não há gravação. O `PlayerState`, os outros slots e a economia não mudam.

Três testes novos de `DropWearPersistenceTests` executam o `SaveStore`
real com adaptador host de serialização. Um diretório no caminho do
arquivo temporário força falha real de I/O: a aparência e os dois JSONs
permanecem iguais; uma gravação posterior não confirma a roupa recusada.
Também cobrem o sucesso com dois candidatos da mesma categoria e o
drop sem peça compatível. Após extrair a lógica antiga sem mudar seu
comportamento, 7/8 passaram; com rollback, 8/8. .NET 10 local em alvo
temporário, CI com .NET 8; harness geral 71/71, fila 67/67, governança
11/11 e XML 9/9. A UI, a semântica de JsonUtility no Unity e a
persistência no Android continuam pendentes; use um save descartável.

### #227 — identidade do histórico antes de débito/crédito

O serviço offline já reservava o ID antes de alterar o estado, mas não validava o
retorno da fábrica. ID nulo/vazio podia gerar um estado que o SaveStore recusaria;
ID duplicado criava registros indistinguíveis. Um ledger nulo também causava
exceção somente após a mutação. O serviço agora lança InvalidOperationException
antes de tocar saldo, pontos ou resgates se o ledger estiver ausente, o ID for
nulo/vazio/espaços ou já existir (comparação ordinal). Não tenta consertar o
histórico antigo nem altera formato/decoder do save; não é deduplicação retroativa,
idempotência de requisição ou garantia de concorrência.

Regressões adicionadas a LocalStoreAtomicityTests (sem alterar testes existentes):
6 falhas reproduzidas no host anterior; 83/83 C# após correção; gate da fila
67/67 e harness de integridade de save 13/13, ambos aprovados. Os casos usam
estados sintéticos e fábrica injetada. A execução no Unity, falhas de energia,
concorrência, interações de loja e persistência em Android continuam pendentes.
