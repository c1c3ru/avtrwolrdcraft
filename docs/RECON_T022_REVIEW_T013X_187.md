# T022/REVIEW/T013-X: revisão do cruzamento T013 × T022 (R5) (#187)

`tools/recon_t022_review_t013x.py` refaz, a partir só dos 3 payloads dos
APKs do T001, o que a reconciliação (trabalhador C) afirmou no R5. Depois dá
um veredito por item, R5.1 a R5.5, sem ampliar o escopo para o pai T022.

Saídas em `out/recon/tasks/T022/REVIEW/T013-X/`:
- `rehash_entries.jsonl`: uma linha por entrada ZIP, com caminho, índice,
  método, tamanho, CRC, SHA-256 do conteúdo descomprimido e o offset do
  cabeçalho local, que o inventário não registra;
- `result_187.json`: checagens e vereditos;
- `notes_187.md`: resumo.

## O que foi refeito

1. **APKs:** o SHA-256 e o tamanho dos 3 APKs foram conferidos com o
   `baseline.json` e com o inventário T013, inclusive o
   `split_UnityDataAssetPack.apk` de 1.537.516.203 bytes. O arquivo vem do
   Git LFS do repositório e foi re-hashado aqui pela primeira vez.
2. **Entradas:** as 201 entradas foram lidas inteiras, com o CRC do ZIP
   conferido. Caminho, tamanho, tamanho comprimido, CRC, método e SHA-256
   foram comparados com o inventário: **0 divergências**.
3. **Os 2 insumos do T022:** o `libil2cpp.so` (split ARM64 #2) e o
   `global-metadata.dat` (base.apk #36) foram re-hashados do APK. Os dois
   batem com o baseline (`selected_members`) e com os arquivos fixados em
   `out/recon/il2cpp/`.
4. **Os 5 ELFs:** o re-hash bate com o baseline, total de 95.076.360 bytes.
5. **Recontagem:** 201 entradas, 78 classificadas e 123 `unknown`; o
   `entry_kinds` e os 5 grupos de conteúdo repetido são iguais ao inventário.
6. **Insumos da revisão:** o inventário, o baseline e o `result.json`/`notes.md`
   do trabalhador C foram re-hashados e batem com os SHAs registrados no T022.

## Vereditos

| Item | Antes (reconciliação) | Agora | Por quê |
|---|---|---|---|
| R5.1 — os 2 insumos ancorados | accept | **accept** | Re-hash do membro do APK = baseline = arquivo fixado. |
| R5.2 — os 3 APKs (201/201) | accept, com ressalva | **accept** | A ressalva do datapack sem re-hash local caiu: o payload foi re-hashado. |
| R5.3 — os 5 ELFs e o metadata | accept | **accept** | SHAs e `entry_kinds` conferem. |
| R5.4 — as 123 unknown | accept-partial | **accept-partial** | Contagem, bytes (212.009.370) e conteúdo conferem. A ausência de código não é certificada aqui. O ZIP-123 (na main) leu as 123: 103 sem código e 20 unknown com registro próprio. Esta revisão não reclassifica. |
| R5.5 — o datapack | pending | **accept-partial** | A identidade do APK e do membro `datapack.unity3d` (1.333.310.829 bytes) foi re-hashada de forma independente. O conteúdo interno e a relação com código ficam fora do escopo. |

## Limites

Não certifica os gaps R6, o pai T022 nem conteúdo interno de UnityFS ou
asset. A mesma sessão escreveu o ZIP-123 e esta revisão, então ela é
independente da reconciliação (trabalhador C), mas não do ZIP-123. Evidência
STATIC, `game_executed=false`. A fila não foi alterada.

## Conferência

Sem os 3 APKs completos, o teste fixado é pulado.

```
python3 tools/recon_t022_review_t013x.py --check
python3 -m pytest -q tools/test_recon_t022_review_t013x.py
```
