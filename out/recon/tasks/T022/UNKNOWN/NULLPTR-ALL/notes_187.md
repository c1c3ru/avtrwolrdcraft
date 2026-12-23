# T022/UNKNOWN/NULLPTR-ALL: os métodos sem ponteiro, classificados (#187)

Os nulos vêm do `methods.jsonl` canônico (PR #298); a classe vem dos flags do MethodDef, das flags de implementação e do tipo que declara o método, no `global-metadata.dat` fixado (`tools/recon_t022_null_pointers.py`). O `metadata_methods.jsonl` local, que bloqueava a proposta, não é entrada.

## Contagens da proposta

| Contagem | Agora | Proposta |
|---|---:|---:|
| null_total | 10336 | 10336 |
| assembly_csharp_null | 590 | 590 |
| methods_total | 120743 | 120743 |
| images | 96 | 96 |

Classificados + unknown = nulos: **sim** (10335 + 1 = 10336).

## Por classe

| Classe | Todas as imagens | Assembly-CSharp |
|---|---:|---:|
| abstrato (sem corpo) (`abstract`) | 3172 | 370 |
| definição de método genérico (`generic_method_definition`) | 1767 | 89 |
| membro de tipo genérico (`generic_type_member`) | 5396 | 131 |
| sem motivo no metadata (`unknown`) | 1 | 0 |

## Contraprova

As mesmas regras aplicadas aos métodos que têm ponteiro: chamada interna 1840, P/Invoke 37, implementado pelo runtime 754; sem classe 107776. Nenhum método abstrato, definição de método genérico ou membro de tipo genérico tem ponteiro, então essas três classes separam exatamente os nulos.

## Limites

Uma classe diz por que o metadata não espera ponteiro direto; não prova que o método é inalcançável ou inexistente em tempo de execução. Evidência STATIC, `game_executed=false`. A tarefa segue `pending` até a revisão independente.
