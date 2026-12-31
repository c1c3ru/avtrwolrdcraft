# T026 lote 27: revisão da exclusão das 45 máquinas de QA/automação (#187)

Ferramenta: `tools/recon_t026_exclusion_review.py` (`--check` falha se as
saídas versionadas mudarem). Testes: `tools/test_recon_t026_exclusion_review.py`.
Saídas: `out/recon/tasks/T026/STATE_MACHINE/<token>/exclusion_review_batch27.json`
e `exclusion_review_batch27.md` de cada máquina, com o resumo
`reports/recon/t026_batch27_exclusion_review.json`.

Os nomes são exclusivos desta revisão, para não substituir `result.json` e
`notes.md` de outros lotes. Os 90 arquivos restaurados sob os novos nomes
são os mesmos blobs do commit `f1139149940ac8684a897451ad9223eb9409ab75`;
na main `21ded50`, os 90 caminhos genéricos já tinham conteúdo diferente.
O resumo não mudou. A verificação host compara os documentos com o resumo
e com a serialização atual (normaliza apenas a ordem das chaves JSON nas
linhas de critérios do Markdown) sem executar a análise do binário. Para reproduzir
`--check` integral, ainda são necessários o par de entradas fixado e o census.
Nenhum parecer, aceitação ou estado da fila é atualizado por esta migração.

## O que mudou desde os lotes 20–24

As 45 máquinas `excluded_reimplementation_scope_only` ainda pendentes são as
que a adjudicação de 2026-12-12 (`reports/recon/adjudication_reclassification.json`)
deixou como parciais. Os motivos eram dois: alvos de chamada sem nome, porque
faltava o índice de métodos, e o census de fluxo, que parava nas tabelas de
salto dos estados. Agora o índice `metadata_methods.jsonl` está disponível
localmente (gerado por `tools/recon_il2cpp.py` a partir do APK, com o SHA-256
fixado), e a ferramenta varre linearmente toda a janela do `MoveNext`. Com isso,
foram inventariados 4.382 BL, contra 3.826 chamadas no census.

O critério é o mesmo dos lotes 20–24 (`reports/recon/adjudication_verdict_standard.md`,
P1–P6): chamados com nome classificados, alvos sem nome caracterizados como
não-jogo, nenhuma chamada indireta sem alvo na própria máquina, gatilho
restrito a QA, inventário completo da janela, nenhum ciclo de vida inventado.
Foi acrescentada a checagem de direção: a máquina não inscreve handler em
evento do jogo.

Classificação dos alvos sem nome, pela seção do binário: `.plt` são
importações, `.text` é o runtime nativo do IL2CPP, e todo código gerenciado
fica na seção `il2cpp`, com o Assembly-CSharp em `0x1c51210–0x23dcc08`. Nenhum
alvo sem nome cai na faixa do jogo.

## Resultado

- **33 aceitas como registro da exclusão** (antes: 0 de 45).
- **12 parciais:**
  - 10 têm chamada indireta (BLR) sem alvo dentro da própria máquina. São
    delegates passados pelo chamador ou despacho virtual:
    `02001388`, `020013a0`, `020013ad`, `020013af`, `020013b0`, `020013cb`,
    `020013cd`, `020013d2`, `020013eb`, `02001419`.
  - 2 inscrevem um handler em evento do jogo
    (`DragDropItemBase.add_TryOverrideGetPointerPositionForDragAction`):
    `020013aa` e `020013ca`. É a questão de escopo aberta no §6.4 da
    adjudicação, que continua para decisão.
- Os chamadores diretos do método dono são todos do namespace `PWC.QA` em 36
  máquinas. Em 4 não há chamada direta e em 5 o método dono não foi achado pelo
  nome; os dois casos ficam como desconhecido U3.

"Aceita" tem o sentido limitado dos lotes 20–24: é um registro documentado da
exclusão, não a verificação dela. Nenhum contrato de ciclo de vida é afirmado e
o aceite do pai T026 não é afirmado. Ficam explícitos os internos dos chamados
(U6), a possibilidade teórica de genéricos do jogo instanciados fora da faixa
(U9) e os BR de tabela de salto (U7).

## Na fila

Nada foi gravado. As 45 tarefas dependem de T022–T025, que estão pendentes, então
a ferramenta da fila não permite `claim`. O `done` exige revisão independente,
e este lote não teve.
