# T020 e validação da fila na revisão 2210

Na [issue #187](https://github.com/c1c3ru/avtrwolrdcraft/issues/187), o [PR #186](https://github.com/c1c3ru/avtrwolrdcraft/pull/186) foi integrado em `5bd69a243`. No commit `5b5832641`, os 37 testes de fila passaram. A chamada direta a `recon_queue.validate` sobre a fila versionada falhou em `T026/STATE_MACHINE/020000e8` por exigir responsável e evidência. Dos 297 filhos T026 concluídos, 296 estão sem responsável. A [auditoria histórica](AUDITORIA_T026_2087.md) cobre os 173 da revisão 2087.

## Causa comum dos bloqueios T020

Os 106 registros aceitos permanecem idênticos entre as revisões 2087 e 2210. Os outros 20 registram 24 erros de leitura curta. O [relatório por classe](../reports/recon/audit_t020_2210.json) reúne os IDs, contagens declaradas, mensagens e a busca exata por namespace e nome.

O SHA-256 de cada APK corresponde ao inventário da versão 1.227, código 228. Os dois arquivos de il2cpp_in coincidem byte a byte com os membros do APK base e do split ARM64 segundo seus hashes. A verificação com aapt2 confirmou o pacote e o código 228 em ambos. O split não declara versionName.

Nenhuma das 20 classes PWC.EditorApp aparece entre as 16.859 definições do metadata v31. Assim, falta a definição de tipo usada para reconstruir o layout por essa via. A ausência não demonstra como o tipo foi removido nem prova a causa de cada leitura curta. Os 24 erros vêm da fila e não foram reproduzidos individualmente. Para validar cada ocorrência ainda faltam arquivo, path ID e layout verificável do objeto. A conclusão se limita à versão 1.227. A fila foi preservada.

## Reprodução

Na raiz do repositório com os commits históricos, os dois APKs em assets e o par em il2cpp_in, execute com Bash e Python 3.10 ou superior.

```bash
set -o pipefail
python3 -B tools/audit_t020_2210.py | cmp - reports/recon/audit_t020_2210.json
python3 -B -m unittest discover -s tools -p 'test_audit_t02*.py'
```
