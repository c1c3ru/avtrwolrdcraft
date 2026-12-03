# T043 — Atividades, minijogos, pontuação e puzzles

Estado deste diretório: **preparação de planejamento**, sem execução/aceite de regras de gameplay.

## Artefatos

- `activity-inventory.json`: contagens exatas de componentes candidatos nos payloads `levelN` inventariados por T042, com SHA256 por arquivo.
- `child-planning-specs.json`: cinco especificações de filhos com escopo, dependências, inputs/hash, diretório de saída, perguntas e critério de aceite. O manifesto ainda não foi importado para a fila compartilhada.

## Evidência e limites

O inventário serializado encontrou candidatos em basquete/quadra (level8, level188 e supporting level11), futebol (level29; interação de bola também em level5), air hockey e jogos de arcade (level32), além de um `BasketballSecretsManager` em level168. A associação entre índice BuildSettings e arquivo `levelN` permanece **inferida**, conforme `out/recon/tasks/T042/README.md`; presença de componente não prova acesso, atividade ativa nem comportamento em runtime.

Os filhos cobrem: esportes com bola (inclui a discrepância de uma tacada/múltiplos pontos), hockey, basquete arcade, corrida e jogos/fluxo de tickets do arcade (dança, claw, prêmios). Gerentes de segredos e slushy secreto foram excluídos como objeto primário: seguem para T044, salvo prova de dependência no fluxo de gameplay. Os candidatos `level5` e `level11` estão registrados como contexto auxiliar e não afirmam minijogos pontuados.

Os censos de coroutine/espera em T032 e de drag em T031 são somente pistas para orientar recuperação. Nenhum temporizador, score, recompensa, reset ou regra foi promovido a fato por esses censos. Os contratos dos filhos devem separar evidência estática, observação original e hipótese; lacunas de execução/referência ficam UNKNOWN/BLOCKED.

## Próxima etapa de coordenação

As dependências T034, T035 e T042 ainda precisam ser aceitas pela fila. Após isso, o coordenador pode revisar e importar `child-planning-specs.json`. A importação modifica `reports/recon/tasks.json` e o histórico da fila, portanto foi deixada para o responsável pelo registro compartilhado. Nenhum filho foi reivindicado.
