# T026: transições medidas das 28 máquinas `conditional_dependency_pending` (#187)

Ferramentas:

- `tools/recon_t026_movenext_paths.py`: caminhada simbólica de uma janela de
  método AArch64 (capstone), uma vez por valor inicial de `<>1__state`.
- `tools/recon_t026_conditional_paths.py`: aplica a caminhada a todos os métodos
  de cada uma das 28 máquinas e confere o resultado (`--check` falha se as
  saídas versionadas mudarem).

Testes: `tools/test_recon_t026_conditional_paths.py` (palavras AArch64 montadas
à mão; não precisam do `libil2cpp.so`).

Saídas: `movenext_paths_187.json` e `movenext_paths_187.md` na pasta de cada
máquina, ao lado dos arquivos dos lotes 04, 25 e 26 (nenhum deles foi
alterado), e o resumo em `reports/recon/t026_conditional_paths_187.json`.

## O que a caminhada faz

- Lê os deslocamentos dos campos no dicionário T023 (`field_offsets.jsonl`):
  enumerador é classe, com `<>1__state` em 0x10 e `<>2__current` em 0x18;
  async é struct, com `<>1__state` em 0x0.
- Parte dos estados -2, -1 e 0 e repete até um ponto fixo com todo estado que
  algum caminho grava de volta. Depois roda um valor acima do maior, como sonda
  "outro".
- Resolve só o que os bytes decidem: desvios pelo estado, por constantes e por
  tabelas de salto em `.rodata` (lidas do `libil2cpp.so` fixado). Qualquer outra
  condição segue os dois lados e conta como condição aberta.
- Acompanha `this` guardado na pilha e lido de volta (isso revelou o estado -3
  dos blocos `try/finally` de `Utils.DownloadAudioClip` e `DownloadTexture`).
- Cada caminho termina em RET, chamada sem retorno, BR sem alvo, saída da janela
  ou limite de laço/passos, e registra o estado gravado, o retorno, as escritas
  em `<>2__current` e as chamadas.

Cada desfecho recebe uma classe:

| Tipo | Classe | Significado |
|---|---|---|
| enumerador | `yield` / `finish` | `MoveNext` devolve true / false |
| async | `suspend` | grava estado ≥ 0 e retorna (await pendente) |
| async | `complete` / `fault` | chama `SetResult` / `SetException` do builder |
| async | `end_unnamed` | grava -2 e retorna, mas o builder é instância genérica sem nome no índice |
| ambos | `throw` | termina numa chamada que não retorna |
| ambos | `cut` | a caminhada parou antes de um fim (limite de laço, BR sem alvo) |

## Resultado

- As 28 máquinas têm tabela por estado de partida no `MoveNext` e o resultado
  dos outros métodos (`.ctor`, `Dispose`, `get_Current`, `Reset`,
  `SetStateMachine`, blocos `finally`).
- Censo de fluxo: janela e bytes iguais nas 28. A caminhada executa todas as
  instruções que o censo alcança em 23; nas outras 5 (todas async) faltam de 6
  a 65 endereços atrás de corte de laço ou só alcançáveis por exceção (U12). Nos
  enumeradores a caminhada passa por corpos que o censo não via (tabelas de
  salto).
- DiffableCs: campos e deslocamentos iguais ao dicionário T023 nas 28.
- Lote 04: o `MoveNext` está no mesmo endereço e na mesma janela nas 18 que têm
  pasta do lote 04. Em 10 delas o desconhecido bloqueante era uma tabela de
  saltos que não dava para ler sem o `libil2cpp.so`. Em 9 era a tabela do
  estado: agora ela é lida, e cada estado leva a um corpo determinado, sem BR
  sem alvo. Em `02000483` era a tabela indexada por um contador (não pelo
  estado), e ela continua sem alvo (U7). Nas 5 async do lote 04
  (`02001024`, `02001025`, `02001031`, `02001032`, `02001033`) o bloqueio era o
  mapa das regiões de exceção, e isso **não** é respondido aqui (U1).
- As 10 máquinas sem pasta anterior (`0200103e`–`02001045`, `0200104e`,
  `02001060`) ganham a primeira tabela medida.

## Desconhecidos registrados

| Id | Em | O que fica aberto |
|---|---:|---|
| U1 | 28 | arestas de exceção não modeladas |
| U2 | 28 | condições sobre dados além do estado (os dois lados seguidos) |
| U3 | 28 | efeitos dos métodos chamados |
| U4 | 28 | quem cria e inicia a máquina |
| U5 | 13 | caminhos cortados pelo limite de laço |
| U6 | 20 | limite de caminhos atingido em algum estado |
| U7 | 1 | BR sem alvo resolvido |
| U8 | 17 | chamada indireta BLR no `MoveNext` |
| U10 | 3 | imediato gravado no deslocamento do estado que nenhum caminho grava (`0200042e` -3, `0200043e` um float, `02001060` 2) |
| U11 | 3 | fim -2 com builder genérico sem nome (`02001032`, `02001042`, `02001043`) |
| U12 | 5 | endereços do censo que nenhum caminho executou |

## Limites

Isto é evidência do corte medido para revisão independente
(`evidence_for_review`). Não certifica ciclo de vida, não aceita o pai T026 e
não muda a fila: as 28 seguem `pending`, e o `claim` continua bloqueado pelas
dependências T021–T025. `game_executed=false`.
