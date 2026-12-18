# Padrão de proveniência — saídas da Onda A do T021

**Escopo:** todos os artefatos produzidos pelos filhos da Onda A do T021
(`out/recon/tasks/T021/*/**`). **Status:** PROPOSTO (filho
T021/TOOLS/requirements) — não aplicado a `tools/` nem a nenhum artefato
existente; a aplicação é decisão do coordenador.

**Motivo (F10):** `reports/recon/il2cpp_bootstrap.json` não registra
gerador, versão nem comando — sua origem só foi estabelecida por leitura
do código (`tools/recon_il2cpp.py run()`). O contraste é
`tools/recon_baseline.py`, que registra `collector_version` +
`collector_sha256` em cada saída. Este padrão espelha o baseline e o
estende a gerador + versão + comando + SHA do coletor por artefato.

## 1. Campos obrigatórios em todo artefato JSON

Todo arquivo `.json` produzido pela Onda A carrega um objeto `provenance`
(ou, quando o esquema do artefato já prevê, os mesmos campos no nível
superior — como faz o `baseline.json`):

```json
{
  "schema_version": 1,
  "generator": {
    "tool": "nome-do-script.py",
    "version": "1.0",
    "command": "comando exato executado, com argumentos",
    "collector_sha256": "<sha256 do arquivo do script gerador, medido em tempo de execucao>"
  },
  "collected_at": "<ISO 8601 UTC, ex. 2026-12-18T11:40:00+00:00>",
  "inputs": {
    "<caminho do insumo>": {
      "bytes": 123,
      "sha256": "<sha256 medido em tempo de execucao>"
    }
  }
}
```

Regras:

1. **`collector_sha256` é o SHA-256 do próprio script gerador**, lido do
   arquivo em tempo de execução (`hashlib.sha256` sobre os bytes do
   script), nunca digitado à mão nem copiado de outro documento. É o
   mecanismo do `recon_baseline.py` (`digest_stream(Path(__file__))`).
2. **`version` é a versão do gerador**, incrementada a cada mudança de
   comportamento (ex.: `tables-verify-1.0` → `1.1` quando a leitura do
   cabeçalho foi corrigida). A versão sem o SHA não basta; o SHA sem a
   versão não basta.
3. **`command` é a invocação exata**, incluindo argumentos e diretório de
   trabalho quando relevante. Um comando que não reproduz a saída não
   cumpre o padrão.
4. **`inputs` lista todo insumo lido**, cada um com `bytes` e `sha256`
   medidos na execução — nunca copiados do registro da fila nem de outro
   artefato. Insumo cujo SHA não confere com o registrado é divergência
   registrada, nunca correção silenciosa.
5. **Nada é digitado à mão na prosa:** endereços, contagens e SHAs
   citados em texto vêm de valores gerados mecanicamente; hex nunca é
   escrito à mão.
6. **`collected_at` em UTC**, formato ISO 8601 com fuso explícito.

## 2. Artefatos não-JSON (.jsonl, .txt, .md)

`.jsonl` e outros formatos de linhas não carregam proveniência por linha.
Cada um ganha um **sidecar** `<mesmo-nome>.provenance.json` no mesmo
diretório, com os campos da §1, mais:

```json
{
  "artifact": "metadata_methods.jsonl",
  "artifact_sha256": "<sha256 do artefato, medido apos a escrita>",
  "artifact_lines": 120743,
  "...": "(demais campos da secao 1)"
}
```

O SHA do artefato é medido **após** a escrita, pelo próprio gerador, e
comparado ao SHA registrado (quando houver) como alvo de reconciliação:
igualdade confirma; diferença é divergência registrada, nunca falha
escondida.

## 3. Reprodutibilidade do ambiente

- Versões de dependências **fixadas** (`pacote==x.y.z`), nunca faixas
  (`>=`), nos arquivos de requirements — ver
  `requirements_reconciliation.json` (filho T021/TOOLS/requirements).
- O pin só vale se a versão estiver **instalada e verificada no ambiente
  de execução** (import executado com sucesso + versão lida do pacote).
  Versão que não pode ser verificada no ambiente é registrada como tal,
  não fixada por palpite.
- Ferramentas externas ao repo (NDK, Cpp2IL, `tools/venv`) são registradas
  por caminho + versão observada, nunca assumidas.

## 4. O que este padrão NÃO faz

- Não reescreve artefatos existentes (ex.: o `il2cpp_bootstrap.json`
  continua sem proveniência; sua origem documentada é a leitura do
  código — F10 fica registrado como limitação histórica, não corrigido
  retroativamente por este filho).
- Não substitui revisão independente: todo filho da Onda A segue para
  revisão independente antes de qualquer veredito `done`.

## 5. Exemplo aplicado (esta Onda A)

- Filho 6: `tables_verification.json` e `result.json` carregam
  `generator` (ferramenta + versão + comando + `collector_sha256`) e
  `inputs` com bytes + SHA medidos; os `.jsonl` regenerados têm SHA
  medido após a escrita (`metadata_methods.jsonl` reproduziu o SHA
  registrado `7d6a73ce…` byte a byte).
- Filho 9: `requirements_reconciliation.json` segue a mesma estrutura;
  este documento é o artefato de padrão em si, com proveniência no
  `result.json` do filho.
