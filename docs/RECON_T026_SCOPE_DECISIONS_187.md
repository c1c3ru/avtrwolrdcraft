# T026: decisões de escopo de 2026-12-22 (#187)

Ferramenta: `tools/recon_t026_scope_decisions.py` (`--check` falha se as saídas
versionadas mudarem). Testes: `tools/test_recon_t026_scope_decisions.py`.
Saídas: `reports/recon/t026_scope_decisions_187.json` e
`scope_decision_187.md` na pasta de cada máquina.

## Decisões

| Máquina | Dono | Decisão | Motivo |
|---|---|---|---|
| `020000cd` | LevelLockPositionItemHandler | entra | `OnBeginDragAction` inicia `"FollowCoroutine"` pelo nome; 10 instâncias nos assets |
| `02000536` | StarsPass.StarsPassViewManager | entra | `Init` termina iniciando `"FinalizeInitCoroutine"` pelo nome; 1 instância |
| `02000067` | LeanTester | fica fora | testador da LeanTween, 0 instâncias, sem chamador fora dele mesmo |
| `020013aa` | PWC.QA.Autoplay.QAAutoPlayLevel | fica fora | a inscrição em evento do jogo é feita pelo próprio robô de QA |
| `020013ca` | PWC.QA.Autoplay.QAAutoPlayUtils | fica fora | idem |

As três primeiras respondem às `decision_needed` da revisão de escopo
(PR #288): a pessoa respondeu "Aceitar a proposta" em 2026-12-22T00:12Z. As duas
últimas respondem ao bloqueio `directionality_no_game_to_qa_subscription` do
lote 27: a pessoa respondeu "Aceitar a exclusão" em 2026-12-22T00:33Z.

## Iniciadas pelo nome

A revisão de escopo não achou chamador direto de `020000cd` e `02000536`
porque o jogo chama `MonoBehaviour.StartCoroutine(string, object)` com o nome
do método. A ferramenta refaz a cadeia a partir dos bytes:

1. o literal no `global-metadata.dat` (índice único);
2. o token de uso de metadados `(5 << 29) | (índice << 1) | 1` gravado num slot
   de dados do `libil2cpp.so`;
3. a entrada da GOT que aponta para esse slot (relocação `R_AARCH64_RELATIVE`);
4. o `adrp`/`ldr` dessa entrada dentro do método que inicia a máquina e a
   chamada a `StartCoroutine` logo depois.

Nas duas a cadeia fecha (`proven: true`).

## Limites

A fila não muda aqui: as cinco seguem `pending` com a disposição atual. Esta é
a decisão registrada, com a evidência, para o passo que a aplicar (o `claim`
segue bloqueado pelas dependências T021–T025). As duas que entram passam a
precisar da reconstrução dos estados, como as outras obrigatórias.
`game_executed=false`.
