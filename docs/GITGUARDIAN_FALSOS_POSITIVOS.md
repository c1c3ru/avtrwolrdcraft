# GitGuardian: falsos positivos de "segredo"

O GitGuardian analisa os PRs deste repositório em busca de credenciais (chaves de API, tokens, senhas). Aqui ele costuma dar falso positivo, e este documento explica por quê e como tratar cada alerta.

## Por que o GitGuardian se confunde aqui

O jogo tem **segredos** no sentido de jogabilidade: partes escondidas que o jogador descobre ou resolve num nível. O código original e a reconstrução usam muitos nomes com `secret`, por exemplo:

- `LevelSecretSolveBroadcaster`, `LevelOnSecretSolvedEvent`, `LevelOnSecretSolvedEventGuidBased`
- `GeneralSecretsManager`, `PWCSecretsToAchievementsManager`, `NewSecretBadge`
- campos como `SecretFullId` e `secretLeveTypeName`

Além disso, as saídas da análise estática (`out/recon/`) estão cheias de identificadores, GUIDs, endereços e valores hexadecimais lidos do binário.

O detector "Generic High Entropy Secret" junta duas pistas: um nome que lembra credencial (`secret`, `token`, `key`...) e um valor com cara de aleatório. Neste projeto as duas pistas aparecem juntas o tempo todo, sem que haja credencial nenhuma.

## Caso registrado: PR #267 (19/12/2026)

- **Incidente:** 43597380, "Generic High Entropy Secret".
- **Arquivo:** `out/recon/tasks/T024/INTERFACES/dispatch/result.json`, linha 93.
- **O que era:** o campo `non_token_block`, com um intervalo de dois endereços de memória do binário analisado. O nome do campo contém `token` e o valor é hexadecimal, por isso o alerta.
- **Decisão:** falso positivo, sem credencial a revogar. O incidente foi marcado como falso positivo no painel do GitGuardian em 21/12/2026.

## O `.gitguardian.yaml` (PR #277)

Desde o PR #277, a raiz do repositório tem:

```yaml
version: 2

secret:
  ignored_paths:
    - 'out/recon/**/*'
```

- **O que faz:** tira da busca por segredos tudo dentro de `out/recon/`, que é saída gerada pela análise.
- **Quem lê com certeza:** o ggshield (CLI e hook de pre-commit), segundo a [documentação de configuração](https://docs.gitguardian.com/ggshield-docs/configuration).
- **Quem pode não ler:** a documentação do GitGuardian não diz se o check que roda nos PRs do GitHub respeita esse arquivo. Se um alerta em `out/recon/` voltar a aparecer num PR, a saída documentada é a [exclusão por caminho de arquivo](https://docs.gitguardian.com/secrets-detection/customize-detection/exclusion-rules) nas configurações do workspace no painel do GitGuardian.
- **O que não cobre:** nomes com `secret` também aparecem em `reports/` e no código-fonte, e essas pastas continuam sendo analisadas de propósito, para que uma credencial de verdade não passe despercebida.
- **Alertas antigos:** o arquivo não fecha incidentes que já existem. Esses são marcados à mão no painel.

## Como tratar um alerta novo

1. Abra o arquivo e a linha que o alerta aponta, no commit indicado.
2. Veja o nome do campo e a forma do valor, sem copiar o valor para issues, PRs ou conversas.
3. É falso positivo quando o valor é um identificador do jogo (GUID, id de segredo de nível, nome de tipo), um endereço ou dado lido do binário, ou um hash de evidência.
4. É segredo real quando o valor é uma chave de API, token de acesso, senha ou chave privada de algum serviço (Unity Services, Google Play, assinatura do APK etc.). Nesse caso, revogue e troque a credencial no serviço de origem antes de qualquer outra coisa, e depois tire o valor do repositório.
5. Se for falso positivo, abra o incidente no painel do GitGuardian e ignore-o com o motivo de falso positivo.
6. Se o mesmo padrão se repetir numa pasta gerada, avalie incluir a pasta em `ignored_paths`. Não ignore pastas com código-fonte ou configuração.
