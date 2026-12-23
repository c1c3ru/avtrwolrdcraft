# T022/UNKNOWN/NULLPTR-ALL: os 10.336 métodos sem ponteiro, classificados (#187)

`out/recon/tasks/T022/UNKNOWN/NULLPTR-ALL/null_pointers.jsonl`: uma linha por
MethodDef sem ponteiro de código, com token, imagem, flags, flags de
implementação, flags do tipo que declara e a classe (ou `unknown` com o
motivo). Gerado por `tools/recon_t022_null_pointers.py`.

## O bloqueio

A proposta esperava o `metadata_methods.jsonl` local entrar no repositório.
Os nulos agora vêm do `methods.jsonl` canônico (PR #298), gerado do binário e
do metadata fixados; os flags vêm do `global-metadata.dat` fixado.

## Resultado

| Contagem | Agora | Proposta |
|---|---:|---:|
| métodos | 120.743 | 120.743 |
| imagens | 96 | 96 |
| nulos | 10.336 | 10.336 |
| nulos de Assembly-CSharp | 590 | 590 |

Classificados + unknown = nulos (10.335 + 1 = 10.336).

| Classe | Todas as imagens | Assembly-CSharp |
|---|---:|---:|
| abstrato, sem corpo (`abstract`) | 3.172 | 370 |
| definição de método genérico (`generic_method_definition`) | 1.767 | 89 |
| membro de tipo genérico (`generic_type_member`) | 5.396 | 131 |
| sem motivo no metadata (`unknown`) | 1 | 0 |

O único `unknown` é `IActivationFactory.ActivateInstance` (imagem
`__Generated`): método de interface sem a flag abstract. Ficou sem classe
porque outros 43 métodos de interface assim têm código.

## Contraprova

As mesmas regras aplicadas aos 110.407 métodos com ponteiro: nenhum é
abstrato, definição de método genérico ou membro de tipo genérico. Essas três
classes separam exatamente os nulos. P/Invoke (37), chamada interna (1.840) e
implementado pelo runtime (754) aparecem só entre os métodos com ponteiro: o
IL2CPP gera um envoltório para eles.

## Limites

Uma classe diz por que o metadata não espera ponteiro direto; não prova que o
método é inalcançável ou inexistente em tempo de execução. Os métodos
genéricos têm código pelas instâncias (tabela de métodos genéricos, T024).
Evidência STATIC, `game_executed=false`. A fila não muda.
