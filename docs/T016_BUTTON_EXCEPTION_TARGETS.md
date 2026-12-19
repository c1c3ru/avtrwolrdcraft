# T016: o que falta nas chamadas persistentes de botão

Parte da #97. Complementa o [inventário T016](T016_BUTTON_CALLS.md)
sem reclassificar chamadas, editar cenas ou supor ouvintes em execução.
A evidência vem dos dumps versionados de Button e StoreTooltipButton;
o JSON inclui os hashes dos dois dumps e do inventário T016.

| Entre as 15 declarações incompletas | Quantidade | Resultado |
| --- | ---: | --- |
| Método nomeado, alvo nulo | 12 | PathID do alvo é 0; o nome não identifica a instância. |
| Alvo local, método em branco | 3 | A referência está no mesmo arquivo; não há método persistente definido. |

Os dois eventos explicitamente desativados no inventário T016 não estão
nessas 15 declarações. Todos os casos acima registram `m_CallState=2`;
o valor sozinho não prova que a chamada é executada.

| Arquivo | Botão / chamada | Referência local observada |
| --- | --- | --- |
| `level239` | 226 / 0 | StoreTooltipButton 228, mesmo GameObject 15, `_bubble` 142 |
| `level253` | 948 / 0 | StoreTooltipButton 950, mesmo GameObject 43, `_bubble` 526 |
| `sharedassets253.assets` | 359 / 0 | Referência igual ao `m_GameObject` do botão, PathID 91 |

A classe de tooltip tem stubs de `Awake` e `OnClick` em
`out/cpp2il/DiffableCs/Assembly-CSharp/Game/Store/StoreTooltipButton.cs`.
Isso não confirma registro de ouvintes; não preenchemos os três nomes.
O PathID 91 é local a `sharedassets253.assets`, não a `level253`.

## Reproduzir na raiz do repositório

```sh
python tools/reconcile_button_calls.py --output reports/recon/t016_button_calls.json --check
python tools/reconcile_button_exceptions.py --output reports/recon/t016_button_exception_targets.json --check
python -m unittest discover -s tools -p 'test_reconcile_button*.py'
```

Ainda falta confirmar o comportamento dos botões e a navegação em Unity/Android.
