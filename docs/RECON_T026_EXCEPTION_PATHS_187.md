# T026: regiões de exceção das 5 máquinas async bloqueadas no lote 04 (#187)

Ferramentas:

- `tools/recon_eh_tables.py`: lê a tabela de exceções de uma função do
  `libil2cpp.so` (`.eh_frame_hdr` → FDE → LSDA em `.gcc_except_table`): cada
  trecho protegido, o landing pad dele e as cláusulas `catch` pelo tipo C++.
  Também dá nome às chamadas da PLT (`__cxa_throw`, `__cxa_begin_catch`...).
- `tools/recon_t026_movenext_paths.py`: a caminhada do PR #289 ganhou, como
  opção, a aresta de exceção. Sem a tabela, o comportamento é o mesmo de antes
  (o `--check` das 28 continua limpo).
- `tools/recon_t026_exception_paths.py`: aplica as duas às 5 máquinas
  (`--check` falha se as saídas mudarem).

Testes: `tools/test_recon_t026_exception_paths.py` (bytes e palavras AArch64
montados à mão; não precisam do `libil2cpp.so`).

Saídas: `exception_paths_187.json` e `exception_paths_187.md` na pasta de cada
máquina (nenhum arquivo anterior foi alterado) e o resumo em
`reports/recon/t026_exception_paths_187.json`.

## A pergunta do lote 04

As máquinas `02001024`, `02001025`, `02001031`, `02001032` e `02001033` ficaram
paradas na mesma dúvida: qual trecho protegido do `MoveNext` vai para qual
landing pad, qual tratador cada trecho usa e se uma exceção no corpo chega a
`SetException`. Essa informação é a tabela de exceções da função, que o
unwinder C++ usa em tempo de execução, e ela está no binário fixado.

## Como a caminhada usa a tabela

Toda chamada dentro de um trecho protegido pode lançar. Então, além de seguir
o retorno normal, o caminho também vai para o landing pad daquele trecho, com
`x1` igual ao seletor que a personality entrega para uma exceção gerenciada. O
IL2CPP embrulha toda exceção gerenciada em `Il2CppExceptionWrapper`, e é esse o
tipo que os `catch` da tabela capturam. Os caminhos são agrupados pelo primeiro
landing pad que tomaram.

## Resultado

| Máquina | Trechos protegidos | Landing pads | Capturam exceção gerenciada | Chegam a `SetException` |
|---|---:|---:|---:|---:|
| `02001024` MPClient.InitInternal | 15 | 12 | 10 | 10 |
| `02001025` MPClient.JoinHost | 33 | 26 | 24 | 24 |
| `02001031` MPHost.AllocateHost | 22 | 19 | 17 | 17 |
| `02001032` MPHost.GetJoinCode | 24 | 20 | 18 | 18 (builder genérico sem nome) |
| `02001033` MPHost.InitInternal | 35 | 26 | 24 | 24 |

- A faixa do FDE é igual à janela do método nas 5, e todos os 103 landing pads
  são alcançados, sem corte pelo limite de caminhos.
- Em cada máquina, os 2 landing pads que não chegam a `SetException` são os que
  protegem o próprio tratador: uma limpeza que retoma o desenrolar e um
  `catch (...)` que termina o processo.
- O seletor gerenciado é 1 em todos os trechos do corpo. Isso responde, para
  `02001033`, qual tipo o filtro `w1 == 1` seleciona: `Il2CppExceptionWrapper`.
- `02001025` tem dois tratadores comuns: `0x20c51b0`, que pode terminar em
  `SetResult` (captura e conclui), e `0x20c5330`, que só termina em
  `SetException`. A tabela de cada máquina diz qual trecho vai para qual.
- Em `02001032` o builder é `AsyncTaskMethodBuilder<string>`, uma instância
  genérica sem nome no índice. Por isso o fim pelo tratador aparece como fim
  com estado -2, sem separar falha de conclusão.

## O que continua aberto

| Id | O que fica aberto |
|---|---|
| E1 | se cada chamada de fato lança (toda chamada protegida ganha a aresta) |
| E2 | o resultado da checagem de tipo no tratador (os dois lados são seguidos); exceção C++ que não seja `Il2CppExceptionWrapper` |
| E3 | a aresta de exceção é tomada uma vez por landing pad em cada caminho |

A identidade dos métodos nativos sem símbolo (por exemplo o que retoma o
desenrolar) é inferida pelo padrão, não pelo nome.

## Limites

Isto é evidência para revisão independente (`evidence_for_review`). Não
certifica ciclo de vida, não aceita o pai T026 e não muda a fila: as 5 seguem
`pending`. `game_executed=false`.
