# Revisão de documentos — Reconciliação do T023 (Tipos, layouts e ABI)

**Data:** 2026-12-13. **Base:** main HEAD `5b583264`, `tasks.json` rev 2210,
4.567.858 bytes, SHA-256
`c1c36dfa866ce0aaa4a4bcc7ae97f07bc152894848877392c062419e9b61ebdd`
(cópia local `tasks_main.json`, SHA re-medido e conferido).
Plano mestre: cópia local `plan.md`, 57.766 bytes, SHA-256
`de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff`
(SHA re-medido e conferido).
**Método:** recontagem e comparação literal (string a string), não cópia de
prosa. Nenhuma escrita no GitHub. Zero 429. Nenhum valor de fila alterado.

## 1. Verificação ao vivo (rota alternativa, um arquivo por vez, com pausa)

| Caminho verificado @ `5b583264` | Resultado |
|---|---|
| `AVATAR_WORLD_MASTER_PLAN.md` (raiz) | **HTTP 404** (HEAD, `curl -sI`) |
| `docs/AVATAR_WORLD_MASTER_PLAN.md` | **HTTP 200**, 57.766 bytes, SHA `de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff` — **idêntico** ao `plan.md` baixado (`cmp` sem diferenças) |

Linha da seção T023 no arquivo vivo: **289**
(`#### T023 — Tipos, layouts e ABI`), conferida por `grep -n` no download
fresco — mesma linha que no `plan.md` local.

## 2. Registro do T023 na fila vs seção do plano (linhas 289–294)

Registro `T023` na fila rev 2210, lido de `tasks_main.json`:

| Campo | Valor na fila | Plano (linha) | Veredito |
|---|---|---|---|
| `id` | `T023` | heading L289 | **confere** |
| `title` | "Tipos, layouts e ABI" | L289 `#### T023 — Tipos, layouts e ABI` | **confere** |
| `role` | `lógica` | L291 `lógica; T021–T022; partial.` | **confere** |
| `dependencies` | `[T021, T022]` | L291 `T021–T022` | **confere** |
| `baseline_maturity` | `partial` | L291 `partial` | **confere** |
| `state` | `pending` | — (campo de fila, sem contraparte no plano) | n/a |
| `planning_seed` | `true` | — (campo de fila) | n/a |
| `spec_ref.path` | `AVATAR_WORLD_MASTER_PLAN.md` | arquivo real em `docs/` | **DIVERGE — D1** |
| `spec_ref.heading` | `#### T023 — Tipos, layouts e ABI` | L289, idêntico | **confere** |
| `spec_ref.line` | `289` | L289 | **confere** |
| `input_and_steps` | "fields offsets, value/reference types, arrays, interfaces, delegates, strings e ABI arm64/IL2CPP; conferir offsets por acessos de código e dados, incluindo GC/write barriers e chamadas runtime." | L292, **string idêntica** (comparação literal) | **confere** |
| `outputs` | "dicionário de tipos e contratos de layout versionados." | L293, **string idêntica** | **confere** |
| `acceptance` | "estruturas usadas nos dossiês têm offsets justificados; não confundir objeto managed com estrutura nativa nem renomear acesso incerto como campo conhecido." | L294, **string idêntica** | **confere** |
| `next_action` | "Reconcile inherited evidence and generate bounded child tasks with exact inputs, paths, locks and acceptance before claim." | — (campo de fila; mesmo texto-padrão dos demais pais T021/T022/T024/T025/T026) | n/a |
| `allowed_paths` | `["out/recon/tasks/T023/**"]` | — (campo de fila) | n/a |
| `input_refs` / `evidence_refs` / `unknown_ids` / `attempts` | todos `[]` | — | **ausente** (registro vazio, como o do T024) |
| `owner` / `lease` / `review` | `null` | — | n/a |
| Filhos | **0** | — | **confere com D8 do T024** (ver §5) |

**Resumo do §2:** todo o conteúdo textual do registro do T023 confere
literalmente com o plano (linhas 289–294). A única divergência de conteúdo
é o `spec_ref.path` (D1).

## 3. Divergências documentais encontradas (T023)

| # | Divergência | Evidência |
|---|---|---|
| **D1** | `spec_ref.path` do T023 é `AVATAR_WORLD_MASTER_PLAN.md` (raiz) — arquivo **não existe** na raiz (HTTP 404 verificado ao vivo @ `5b583264`). O correto é `docs/AVATAR_WORLD_MASTER_PLAN.md` (HTTP 200, 57.766 bytes, SHA `de0a67c3…`). O campo `source_doc` do topo da fila já traz o caminho correto; só o `spec_ref` está errado. | HEAD/GET em `raw.githubusercontent.com`, §1 |
| **D2** | `source_doc_sha256` do topo da fila (`7c2bd4dbb3a3e29c12e347cfd66e232996a25ae36303de2e33d29d8cfd70611f`) **≠** SHA do plano atual na main (`de0a67c31a9ccd41954990d8d438d69e49244ec7654374be706a2748a634f9ff`). **Confirma D2 do T024.** Não alterado — decisão de fila, não de T023. | SHA re-medido do `plan.md` e do download fresco |
| **D3** | D1 é **sistêmico, não exclusivo do T024/T023**: os **60 registros** da fila que têm `spec_ref` usam todos o caminho da raiz `AVATAR_WORLD_MASTER_PLAN.md` (recontagem: `Counter` sobre os 908 registros). Inclui T021–T026 (linhas 275/282/289/296/303/310, todas com `path` raiz). Qualquer correção de `spec_ref.path` precisa atingir os 60, não um só. | Recontagem em `tasks_main.json` |
| **D4** | Observação adicional: o outro hash do topo da fila, `seed_sha256` (`ab08eee1673a35f904e7aef12ef4dec83ed0ea075d07bfcceee760d03f3ea437`), **também ≠** o SHA do plano atual (`de0a67c3…`). Não é o campo citado em D2; registrado apenas como divergência documental adicional, sem alteração. | Topo de `tasks_main.json` |

## 4. D11 do T024 — REFUTADA (leitura errada da reconciliação do T024)

A reconciliação do T024 afirmou (tabela §3, D11): *"Plano mestre diz T025
depende de 'T024–T025' (linha 305); a fila diz T022, T023, T024"* — e
classificou isso como erro do plano ("T025 dependendo de si mesmo").

**Leitura independente, feita por mim no `plan.md` e confirmada no download
fresco ao vivo:**

- **Linha 303:** `#### T025 — Recuperação de corpos por método`
- **Linha 305:** `- **Papel / dependências / maturidade:** lógica; T022–T024; planned.`

O plano diz, na seção do T025, que o T025 depende de **T022–T024** — o que
**confere exatamente** com a fila (`dependencies: [T022, T023, T024]`).

A cadeia `T024–T025` existe no plano, mas **na linha 312, na seção do T026:**

- **Linha 310:** `#### T026 — Coroutines, async, eventos e máquinas de estado`
- **Linha 312:** `- **Papel / dependências / maturidade:** lógica; T024–T025; planned.`

E a linha 312 também confere com a fila (`T026.dependencies: [T024, T025]`).

**Veredito: D11 NÃO se sustenta.** É uma atribuição de linha errada: o
conteúdo de "T024–T025" pertence ao T026 (linha 312), não ao T025
(linha 305). Não há "T025 dependendo de si mesmo" no plano; não há erro de
dependência do plano nas linhas 305/312. A decisão de fila pendente que o
T024 registrou ("corrigir o erro de dependência do plano na linha 305",
§8) **não tem objeto** — nada a corrigir nessas linhas.

## 5. O que a reconciliação do T024 afirmou sobre o T023 — verificação

| Afirmação do T024 | Verificação contra a fila rev 2210 | Veredito |
|---|---|---|
| D8: "T023 tem 0 filhos, sem reconciliação" | Recontagem: **0 registros** com `parent_id == "T023"` entre os 908. Nenhuma reconciliação do T023 existe na fila. | **confere** |
| Unknown `T024/t023_unreconciled` (§5) | A string `t023_unreconciled` **não ocorre** em nenhum registro da fila rev 2210. Correto: é um unknown *proposto* pela reconciliação do T024, ainda não presente na fila. | **confere** (ausência esperada) |
| §8: "T023 (reconciliação — 0 filhos)" | 0 filhos, confirmado acima; reconciliação do T023 é o trabalho corrente. | **confere** |
| D8 (parte do T022): "T022 só tem 1 filho done (5 tokens piloto de 36.421 MethodDefs)" | Recontagem: T022 tem **1 filho**, `T022/PILOT_INDEX/b63661fa60c2`, estado `done`, título "Revisar joins token/endereço dos cinco métodos piloto" — confirma "1 filho done" e "cinco métodos piloto". O universo de 36.421 MethodDefs vem de `il2cpp_bootstrap.json` citado no T024; **não re-verificado** nesta revisão de documentos. | **confere** (parcial: universo não re-verificado aqui) |
| §2.1: "a seção do T024 está na linha 296, exatamente como o registro diz" | `plan.md` L296: `#### T024 — Generics, virtual dispatch, reflexão e callbacks`; `spec_ref.line` do T024 = 296. | **confere** |
| Contagens da base (§0): done=667, ready=11, pending=209, blocked=20, rejected=1, total 908 | Recontagem independente: `done 667, pending 209, blocked_external 20, ready 11, rejected 1`, 908 registros. | **confere** |

## 6. Dependências declaradas vs plano — T021, T022, T024, T025 (e T026)

Verificação campo a campo: `dependencies` da fila vs a linha
"Papel / dependências / maturidade" da seção correspondente no plano.
Headings e `spec_ref.line` também conferidos.

| Pai | Deps na fila | Plano (linha citada) | Veredito |
|---|---|---|---|
| T021 | `[T004, T013]` | L277: `lógica; T004, T013; partial.` (heading L275; `spec_ref.line` 275) | **confere** |
| T022 | `[T021]` | L284: `lógica; T021; partial.` (heading L282; `spec_ref.line` 282) | **confere** |
| T023 | `[T021, T022]` | L291: `lógica; T021–T022; partial.` (heading L289; `spec_ref.line` 289) | **confere** |
| T024 | `[T022, T023]` | L298: `lógica; T022–T023; planned.` (heading L296; `spec_ref.line` 296) | **confere** |
| T025 | `[T022, T023, T024]` | L305: `lógica; T022–T024; planned.` (heading L303; `spec_ref.line` 303) | **confere** |
| T026 | `[T024, T025]` | L312: `lógica; T024–T025; planned.` (heading L310; `spec_ref.line` 310) | **confere** |

**Nenhuma divergência de dependências entre fila e plano em T021–T026.**
A única divergência de `spec_ref` nesses seis pais é o `path` da raiz
(D1/D3), comum a todos.

## 7. Conclusão

- **Confere:** todo o conteúdo do registro do T023 (título, papel, deps,
  maturidade, entradas, saídas, aceite — linhas 289–294, strings literais
  idênticas); heading e linha do `spec_ref`; deps de T021–T026; as
  afirmações do T024 sobre o T023 (D8, unknown `t023_unreconciled`
  ausente da fila, "0 filhos"); D2 do T024; contagens da base.
- **Diverge:** D1 (`spec_ref.path` na raiz, 404 ao vivo), D2 (hash do topo
  da fila ≠ plano atual), D3 (o erro de caminho é sistêmico: 60 registros),
  D4 (`seed_sha256` também ≠ plano atual).
- **Refutado:** D11 do T024 — o plano **não** diz que o T025 depende de
  "T024–T025"; a linha 305 diz "T022–T024" (confere com a fila) e
  "T024–T025" é a linha 312, do T026 (também confere com a fila).
- Nada foi alterado na fila. Correções de `spec_ref.path` (60 registros),
  `source_doc_sha256` e `seed_sha256` são decisões de fila do usuário.

## Arquivos

- Este relatório: `docs-review.md`
- Insumos (não modificados): `../tasks_main.json` (rev 2210, SHA `c1c36dfa…`),
  `../plan.md` (57.766 bytes, SHA `de0a67c3…`)
