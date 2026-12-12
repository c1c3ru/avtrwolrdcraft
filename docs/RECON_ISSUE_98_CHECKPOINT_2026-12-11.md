# Issue #98: auditoria da fila e revisão de evidências (11/12/2026)

Base: `0731d02a45526dcc10d94577e92960a3645e97b2`, fila revisão 2087.
Os números abaixo são estados registrados na fila, não porcentagem de
paridade do jogo nem recertificação de aprovações anteriores.

| Pacote | Estado dos filhos no checkpoint |
| --- | --- |
| T020 | 106 `done`, 20 `blocked_external` |
| T025 | 7 `done`, 9 `ready`, 1 `rejected` |
| T026 | 174 `done`, 275 `pending` |

As 20 classes bloqueadas de T020 são de `PWC.EditorApp`. A fila registra
que não aparecem no binário analisado e que o mapeamento individual de
objetos (arquivo/path ID) ainda depende do datapack e de memória suficiente.
Esse registro não foi revalidado com uma nova extração. O HomePlay
(`T025/METHOD/5fe1bb4a25183678`) continua rejeitado; nenhuma inferência do
dossiê foi promovida a contrato comprovado.

## Bloqueio confirmado na revisão 2087

O validador rejeita a fila versionada: 173 registros `done` de T026 têm
`owner: null`, apesar de guardarem tentativas, pareceres e referências.
Isso já ocorria na base, antes desta correção. Não preencher automaticamente
a autoria: no exemplo `020000e8` a tentativa da fila tem o identificador
do lote, enquanto `claim.json` identifica um worker específico. Cabe
reconciliar as duas fontes e repetir a validação com trilha de auditoria.
A mensagem de erro agora aponta o ID da tarefa que falhou.

## Correção e evidências

- A base falhava em 1 de 35 testes: o teste de revisão independente
  submetia um arquivo diferente da saída declarada pelo filho. O fixture
  corrigido entrega a saída real esperada, sem afrouxar o gate.
- Dois testes adicionais reproduziram lacunas: o pai aceitava um filho
  cujo arquivo tinha mudado após a revisão, e uma tarefa dependente
  podia receber claim com evidência vencida de um neto. Ambos passaram
  somente depois de a verificação conferir os hashes no grafo efetivo.
- Validação desta mudança: 37 testes da fila e 13 de contrato passaram.
  O HomePlay depende do par binário/metadata ausente neste checkout; não
  foi revalidado. A fila viva não foi alterada e nenhum método novo foi
  certificado.

Próxima investigação de T025: usar o dossiê de HomePlay e obter
evidência independente do despacho e do tratamento de chave ausente,
mantendo o aceite funcional separado do veredito administrativo da fila.
