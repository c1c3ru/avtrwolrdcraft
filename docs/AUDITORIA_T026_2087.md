# Reconciliação dos 173 registros T026 sem responsável

A [issue #187](https://github.com/c1c3ru/avtrwolrdcraft/issues/187) aponta a revisão 2087, commit `0731d02a45526dcc10d94577e92960a3645e97b2`. A auditoria usa esse histórico mesmo se o checkout tiver outra fila. Entre 174 filhos concluídos, apenas `execute-next-frame` já tinha responsável e ficou fora do recorte.

O [CSV](../reports/recon/audit_t026_2087.csv) mantém uma linha por tarefa. Os 173 arquivos `out/recon/tasks/<task>/claim.json` correspondem ao ID e ao SHA-256 registrados na fila. Cada tarefa tem uma tentativa concluída.

- Em 171 casos, o identificador de lote da tentativa difere do campo `worker` do claim. Esses campos podem representar funções diferentes. Não há vínculo comprovado que autorize escolher um deles como responsável.
- Em `020017ff` e `0200181c`, falta `worker`. O campo `owner` do claim identifica uma classe de código.
- Os 173 pareceres finais coincidem com o aceite registrado. 49 tarefas tiveram rejeição anterior. A coluna `history` enumera os arquivos em `reports/recon/<nome>.json` na ordem de revisão, incluindo a segunda reavaliação do sublote 4. Em `020010c1`, o sublote 7 reavaliou separadamente a rota e o intervalo de linhas da classe.

A autoria permanece em aberto nos 173 casos. Para alterar a fila, é preciso obter o registro de atribuição dos lotes e confirmar qual identificador responde por cada entrega. A conferência documental não certifica a implementação nem a independência dos revisores.

## Reprodução na raiz do repositório

Requer Python 3.9+ e o commit indicado disponível no Git local. O teste compara o CSV regenerado em memória com o arquivo salvo.

```sh
python3 tools/audit_t026_2087.py
python3 -B -m unittest discover -s tools -p test_audit_t026_2087.py
```
