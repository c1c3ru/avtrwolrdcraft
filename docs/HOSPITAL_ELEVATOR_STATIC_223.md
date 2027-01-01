# #223 — Evidência estática dos elevadores do hospital (F1/F2)

Recorte da [issue #223](https://github.com/c1c3ru/avtrwolrdcraft/issues/223) sobre a main
`21ded50d73490158ae1442e6ac7703b703f5fab1`. A reconciliação anterior dos sete
nomes e 32 índices já está em [SCENE_UNLINKED_EVIDENCE](SCENE_UNLINKED_EVIDENCE.md).
Não a repetimos. Este recorte usa os registros serializados versionados de
MonoBehaviour e o inventário independente de GameObjects/componentes T042,
sem extrair novo binário ou alterar o cliente.

## Evidência

O componente de mapa `WorldBuilding` em level4, PathID 6899, building type
88 (Hospital_T1S4), declara default LevelType 147 e adicionais [149, 148].
Há componentes WorldBuildingLevel para 147/148/149 (8572/7251/7021).
O crosswalk associa 147/148/149 aos builds candidatos 139/140/141; a
convenção build→payload permanece inferida. O campo serializado isFree=0
não determina sozinho a disponibilidade em execução.

| Payload candidato | Elevador / CrossDropArea | Lista de LevelType | Botões registrados (índice → candidato) |
|---|---|---|---|
| level139, Hospital F1 | 3526 / 3792 | [147,148,149] | 3332: 0→147; 4050: 1→148 |
| level140, Hospital F2 | 2959 / 3152 | [147,148,149] | 3381: 0→147; 3520: 2→149 |

O botão 3898 em level139 (GameObject 243, índice 2) aponta para o elevador,
mas **não consta** em sua lista de botões. O relatório preserva essa distinção
e não o promove a rota. A junção usa `_file` + `_path_id`, PPtr local e
backreference exata, conferindo dono e tipo pelo inventário T042.
IDs iguais em arquivos diferentes não são equivalentes.

A leitura índice→elemento de CrossDropArea é uma interpretação candidata:
a lista e os índices são serializados, mas não foi certificada a execução
de OnElevatorButtonClick (chamador de LoadScene registrado em
[RECON_SCENE_NAVIGATION_GRAPH](RECON_SCENE_NAVIGATION_GRAPH_2026-11-23.md)).
Em particular, o botão 4050 é candidato F1→F2 e o 3381 candidato
F2→F1; não há comprovação do toque, animação, carregamento, acesso ou retorno.
O F3 está apenas como referência de destino, não como interior validado.

## Reprodução e limites

- [Manifesto de evidência](../reports/parity/hospital-elevator-static.json) contém as
  identidades, estados serializados, destinos candidatos e SHA-256 dos arquivos de origem.
- `python3 -B tools/audit_hospital_elevator_pair.py --check` compara sem escrever.
- `python3 -B -m unittest discover -s tools -p test_audit_hospital_elevator_pair.py`
  testa a junção e controles negativos de PPtr externo, duplicidade, dono incorreto,
  índice inválido e backreference incompatível. RED 6 falhas, GREEN 6/6.
- Não houve Unity/Android ou original em execução. Não exportar/implementar F2
  como jogável até comprovar no original a passagem F1→F2 e F2→F1 e registrar
  evidência da revisão, aparelho e condições de acesso. A #223 permanece aberta.

Risco R1: relatório/gate estático, nenhum efeito de jogo ou mudança na fila.
