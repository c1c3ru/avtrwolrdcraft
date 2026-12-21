# Triagem GitGuardian — Avatar World RE

Data: 2026-12-21. Repositório: `c1c3ru/avtrwolrdcraft` (público).
Escopo: alertas GitGuardian de 30/out a 06/dez/2026 e o incidente de 19/12 (PR #267).
Método: cada arquivo sinalizado foi lido de volta no GitHub e verificado
linha por linha antes do veredito. Nenhum veredito abaixo se baseia em
busca vazia ou em memória.

## Vereditos

| Data | Alerta | Arquivo | Veredito |
| --- | --- | --- | --- |
| 06/dez 15:52 | Generic High Entropy Secret (16 occ.) | `out/recon/tasks/T015/SCENE/178-26f2af3251328830/scene-contract.json` | Falso positivo (§1) |
| 06/dez 12:51 | Generic High Entropy Secret (40 occ.) | `out/recon/tasks/T015/SCENE/117-e478710654abf19e/scene-contract.json` | Falso positivo (§1) |
| 05/dez 20:02 | Generic High Entropy Secret (7 occ.) | `out/recon/tasks/T015/SCENE/028-c4b193635650bc33/scene-contract.json` | Falso positivo (§1) |
| 30/out 13:52 | Generic Password (4 occ.) | `out/cpp2il/DiffableCs/Unity.Services.Authentication/Unity/Services/Authentication/AuthenticationServiceInternal.cs` | Falso positivo (§2) |
| 30/out 13:52 | Generic Password (3 occ.) | `out/cpp2il/DiffableCs/Assembly-CSharp/PazuCore/PazuCloud/PazuCloudManager.cs` | Falso positivo (§3) |
| 19/dez | Generic High Entropy Secret (1 occ., id 43597380) | `out/recon/tasks/T024/INTERFACES/dispatch/result.json` (PR #267, commit `b20a7ec`) | Falso positivo (§5) |

## 1. Contratos de cena T015 — valores `sha256` (falso positivo)

Os valores longos de alta entropia nesses arquivos são hashes SHA-256
(64 caracteres hex) de conteúdo Unity, registrados por desenho em campos
etiquetados `sha256` — por exemplo, o hash do payload serializado da cena,
do contêiner UnityFS e dos arquivos de evidência reutilizados. Conferido:
cena 178 tem 42 campos `sha256`, cena 117 tem 45, cena 028 tem 2 (mais
GUIDs de instância). Nenhum deles é senha, token ou chave. Não há nada
para rotacionar. Remover os hashes quebraria a rastreabilidade da
reconstrução.

## 2. `AuthenticationServiceInternal.cs` — "password" é nome de parâmetro (falso positivo)

Arquivo descompilado do SDK de autenticação da Unity (Cpp2IL), 1008
linhas, verificado em 21/12:

- 28 linhas contêm a palavra "password" — todas são nomes de tipos,
  métodos ou parâmetros, por exemplo
  `SignInWithUsernamePasswordAsync(string username, string password)`,
  `UpdatePasswordAsync(string currentPassword, string newPassword)`,
  `ValidateCredentials(string username, string password)` e o tipo
  `UsernamePasswordRequest`.
- Os únicos 5 literais string do arquivo inteiro são 2 mensagens de
  depreciação e 3 regex de validação de nome de provedor
  (`^[a-zA-Z0-9]{5,30}$` etc.). Nenhum valor de senha.
- 240 métodos são stubs de corpo vazio (`{ }`).

Ou seja: `password` ali é o nome do parâmetro onde a senha do jogador
seria recebida em runtime. O valor nunca foi escrito no repositório.
Não há nada para rotacionar e nada para remover — remover apagaria a
evidência do RE da superfície de autenticação do SDK. O GitGuardian
dispara pela palavra "password" nos nomes da API.

Justificativa para o painel (copiar): "Decompiled Unity Authentication
SDK API surface: 'password' appears only as parameter/type names (e.g.
SignInWithUsernamePasswordAsync(string username, string password)); no
credential value is present in the file — the only string literals are
deprecation messages and provider-name regexes, and all method bodies
are empty stubs."

## 3. `PazuCloudManager.cs` — `PUBLIC_JWT_PASSPHRASE` (falso positivo)

A única string longa do arquivo é `PUBLIC_JWT_PASSPHRASE`, 128
caracteres hex, pública por nome e embutida no APK distribuído do jogo.
Não é um segredo deste repositório e não há o que rotacionar. Remover
quebraria a evidência do RE.

## 4. Causa raiz: "secret" aqui é gameplay, não credencial

No jogo, "secret" é um conceito de gameplay: partes secretas
(colecionáveis escondidos, segredos de cena, eventos como Retro Hunt,
`LevelSecretSolveBroadcaster` / `LevelOnSecretSolvedEvent`). O código
trata "secret" junto com um código — o SHA-256 do conteúdo do segredo
e os identificadores das cenas secretas. O GitGuardian lê a palavra
"secret" + valores longos de alta entropia e entende como se fosse um
segredo de credencial. São segredos do jogo, não senhas, tokens ou
chaves.

## 5. Incidente da PR #267 (19/12) — qword binário (falso positivo)

Alerta de 1 Generic High Entropy Secret no commit `b20a7ec`
(GitGuardian id 43597380, e-mail de alerta 20/12 00:44 UTC). O único
candidato de alta entropia no diretório sinalizado é
`0x3a880b67b94ccb98`, um qword bruto de 64 bits do `libil2cpp.so`
(addend de relocação) — dado binário, não credencial. Veredito
provisório: falso positivo, a confirmar no painel do GitGuardian.

## 6. Como marcar no painel

A marcação de falso positivo / resolvido só pode ser feita no painel
do GitGuardian, com o login do dono da conta — não há acesso via API
neste fluxo. Para cada alerta acima, usar o veredito e a justificativa
desta página. A conferência das 21 ocorrências do commit `16f7087`
("Complete T015 scenes 130-134") segue pendente no painel: se alguma
ocorrência não for um hash, revogar/rodar a rotação na origem primeiro
e só depois remover do histórico do Git.

## 7. Alertas reais em outros repositórios (fora deste repo)

Estes não são deste repositório; ficam registrados aqui só como
referência cruzada. As correções estão em PRs próprias, sem merge:

- `c1c3ru/radareditais` — `docker-compose.yml` com senha do Postgres
  em fallback dev → PR #62.
- `c1c3ru/prodmais-v2` — `docker-compose.yml` (base) com fallbacks de
  JWT/admin e senha admin literal → PR #10, **mergeada em 21/12**.
  O arquivo `docker-compose.prod.yml` (overlay de produção) já exige
  `JWT_SECRET_KEY` e `ADMIN_PASSWORD` via variável de ambiente. Atenção:
  o `.env.example` traz `ADMIN_USERNAME=admin` +
  `ADMIN_PASSWORD=troque-por-uma-senha-forte`, e o GitGuardian sinalizou
  até esse placeholder como Username Password (incidente #36919521,
  commit `b9abe90`): um placeholder com cara de senha, ao lado de um
  usuário, dispara o detector. A correção é usar placeholders com
  `<>` (ex.: `<defina-uma-senha-forte-no-arquivo-.env>`), que deixam
  claro que não é um valor real. Os valores antigos seguem no histórico
  do Git — rotacionar a senha admin e o JWT se já foram usados em algum
  deploy.
