# T021/TOOLS/requirements — notas de execução (Trabalhador B + retomada B2)

**Veredito proposto: accept-partial.** Reconciliação completa e artefatos
entregues; 2 pins sem verificação em nenhum ambiente (capstone, UnityPy) e
2 pins verificados só no Python do sistema, não no venv-pin (numpy, Pillow).
Detalhe em `result.json` (seção `pin_verification`).

## O que foi verificado e como (Trabalhador B)

Script próprio, Python stdlib apenas: `tools_requirements_scan.py` v1.0
(SHA `cbe8f1e2…` — confere com o `collector_sha256` registrado no
`requirements_reconciliation.json`). Nenhum código do repo foi executado.
Varredura AST de 309 arquivos `tools/*.py` (0 erros de parse), cruzada com
os dois requirements do repo. 7 módulos de terceiros encontrados:

| Módulo | Usado por | Declarado no repo | Proposto |
|---|---|---|---|
| elftools | 4 arquivos il2cpp_* | não | pyelftools==0.33 |
| numpy | 7 arquivos, incl. `recon_callers.py` | não | numpy==1.26.4 |
| PIL | 4 arquivos | não | Pillow==10.2.0 |
| UnityPy | 50 arquivos | `==1.25.4` | UnityPy==1.25.4 |
| capstone | 9 arquivos | `>=5.0` | capstone>=5.0 |
| fsb5 | 2 arquivos | não | fsb5==1.0 |
| lz4 | 1 arquivo | não | lz4==4.4.5 |

- D11 confirmado por recontagem: `elftools` é usado por exatamente os 4
  arquivos (`il2cpp_field_offsets.py`, `il2cpp_lsda.py`,
  `il2cpp_method_usage.py`, `il2cpp_callers.py`).
- F3 confirmado: `numpy` é exigido por `tools/recon_callers.py` (entre 7).
- `provenance-standard.md` entregue: gerador + versão + comando + SHA do
  coletor por artefato, espelhando `recon_baseline.py` (F10).

## Verificação B2 — o ponto do numpy (e dos demais pins)

O `requirements_reconciliation.json` **não registra nenhuma verificação de
instalação**: 0 ocorrências de `1.26.4`, `installed`, `verified` ou
`Pillow`. Verificação refeita por mim (B2), por import + versão lida do
pacote, nos dois ambientes:

**venv-pin** (`python3 -m venv`, Python 3.12.3, sem system site-packages):
`pip list` = pyelftools 0.33, fsb5 1.0, lz4 4.4.5, pip 24.0 — e nada mais.
Imports confirmados: `elftools`, `fsb5`, `lz4` (`__version__` 4.4.5).
`numpy`, `capstone`, `PIL` e `UnityPy`: `ModuleNotFoundError`.

**Python 3 do sistema da VM** (Python 3.12.3, interpretador-base do venv):
`import numpy` → 1.26.4; `import PIL` → 10.2.0; `capstone` e `UnityPy`
ausentes (`ModuleNotFoundError`).

Conclusão honesta, por pin:

- **pyelftools==0.33, fsb5==1.0, lz4==4.4.5 — VERIFICADOS** no venv-pin.
  (O sistema tem lz4 4.0.2+dfsg, diferente do pin; o ambiente de
  verificação é o venv-pin.)
- **numpy==1.26.4, Pillow==10.2.0 — PARCIALMENTE VERIFICADOS**: os números
  são reais — são exatamente as versões instaladas no Python do sistema
  (de onde o trabalhador B evidentemente os tirou) — mas **não estavam
  instalados no venv-pin**. O venv-pin não reproduz o ambiente recon.
- **capstone>=5.0 — NÃO PODE SER FIXADO a partir deste ambiente**: é faixa,
  não pin (viola o §3 do próprio padrão de proveniência), e não há
  capstone instalado em nenhum dos dois ambientes.
- **UnityPy==1.25.4 — NÃO VERIFICADO**: pin herdado do arquivo do repo,
  sem instalação em nenhum dos dois ambientes.

## Correção de registro (B2)

**Nenhum artefato do trabalhador B foi alterado.** Os pins numpy==1.26.4 e
Pillow==10.2.0 não são números falsos, por isso não foram removidos dos
arquivos propostos; o defeito era a ausência do registro de verificação,
agora suprido neste `notes.md` e em `result.json` (alternativa prevista no
acceptance: "registro explícito de que não pode ser fixada"). Nenhum
pacote foi instalado para justificar retroativamente um pin.

## Follow-up F12 (para o coordenador do T004 — registrado, não corrigido)

A matriz T004 (`tool_capability_matrix.json`, task T004) não cobre
validação v31, leitura ELF, registrations, module map nem detecção de
versão Unity. Fica para o coordenador do T004.

## Arquivos

- `requirements_reconciliation.json` (271.959 B; gerador SHA confere)
- `requirements-recon.txt` (proposto, não aplicado)
- `requirements-avatar.txt` (proposto, não aplicado)
- `provenance-standard.md`
- `tools_requirements_scan.py` (v1.0)
- `venv-pin/` (venv do trabalhador B, só com pyelftools/fsb5/lz4)
- `result.json` (veredito accept-partial + tabela de verificação por pin)
- `notes.md` (este arquivo)

## Pendências

1. Fixar capstone (instalar uma versão e verificar import + versão) e
   verificar UnityPy==1.25.4 (instalar e verificar) — ou manter o registro
   explícito de não-fixação e decidir no review.
2. Completar o venv-pin com numpy 1.26.4 e Pillow 10.2.0 (ou registrar o
   Python do sistema como ambiente de execução) para que o ambiente
   isolado reproduza os requirements recon.
3. Nada deste filho foi aplicado a `tools/` — aplicação é decisão do
   coordenador. Desbloqueio dos filhos 4–5: pyelftools==0.33 verificado.
