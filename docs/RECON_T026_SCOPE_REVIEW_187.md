# T026: evidência de escopo das 21 máquinas `unresolved_scope_pending` (#187)

Ferramenta: `tools/recon_t026_scope_review.py` (`--check` falha se as saídas
versionadas mudarem). Testes: `tools/test_recon_t026_scope_review.py`.
Saídas: `scope_review_187.json` e `scope_review_187.md` na pasta de cada máquina,
ao lado dos arquivos dos lotes 25/26, e o resumo em
`reports/recon/t026_scope_review_187.json`.

Nos lotes 25/26 essas 21 máquinas ficaram pendentes por falta do índice de
métodos. Para cada uma, a ferramenta registra:

- **Uso nos assets:** quantas instâncias de MonoBehaviour do tipo dono os assets
  publicados têm (`reports/recon/dump_coverage.json`).
- **Quem inicia a máquina:** o método que a cria, se ele é uma mensagem Unity
  que o motor chama sozinho, e os chamadores diretos achados por varredura de
  B/BL no binário, até 3 níveis.
- **Do que ela depende:** todas as chamadas do `MoveNext`, por varredura
  linear, classificadas como no lote 27.

## Proposta de escopo (para decisão)

| Proposta | Qtde | Máquinas |
|---|---:|---|
| Precisa entrar (`required_candidate`) | 12 | `02000028` DogBall, `0200002c` Frisbee, `0200051d` e `02000539` StarsPass (via tipos com instância), `02000537`, `0200053d`, `0200053f` StarsPass, `0200056f`, `02000574`, `02000579`, `02000581`, `02000585` BWYW |
| Pode ficar fora (`exclusion_candidate`) | 6 | `0200000d`, `0200000e` VideoPacksCreator (0 instâncias); `02000099`, `0200009a`, `0200009b` iTween; `020000b5` Reporter (bibliotecas sem instância nem chamador) |
| Precisa de decisão (`decision_needed`) | 3 | `02000067` LeanTester (tem chamador, sem instância); `020000cd` LevelLockPositionItemHandler (10 instâncias, sem chamador direto achado); `02000536` StarsPassViewManager.FinalizeInitCoroutine (instância, sem chamador direto) |

A proposta é evidência para uma pessoa decidir. Ela não muda a fila nem
certifica ciclo de vida. As 12 "precisa entrar" passariam a exigir a
reconstrução dos estados, como as máquinas obrigatórias.

## Limites

- A contagem de instâncias não vê objetos criados em tempo de execução
  (`AddComponent`, prefab carregado por nome).
- Os chamadores são só chamadas diretas. Delegate, reflexão, `SendMessage` e
  evento de animação disparado pelo motor não aparecem. Por isso os 3 casos
  sem chamador direto ficam para decisão.
- `game_executed=false`.
