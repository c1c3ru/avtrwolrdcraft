# 02000581 — BWYW.BWYWProgressStickerManager `<Start>d__10`

## Status

**Pending-candidate (accept-partial)** — aguardando revisão independente. Não é um claim done.

## O que é

Coroutine `Start()` do `BWYWProgressStickerManager` (type_definition_index 1407, token `0x06001fff`, mdi 8190). MoveNext `0x1d650f8..0x1d6540c` (788 bytes).

## Evidência

- Censo `.json`/`.bin` baixados frescos da main (rev 2210, HEAD `d59ef7f3`); SHAs conferidos contra a spec.
- **Censo COMPLETO**: 197/197 instruções, 32/32 chamadas (29 BL + 3 BLR), 30/30 taken, 1 RET (`0x1d65404`). Nenhuma instrução linear-only; sem jump table.
- `file_offset` `0x1d610f8`, delta `0x4000` a partir de **20 metadata_targets próprios** (unânime). Cross-check de bytes no `.so` OK.
- Owner `.cs` com 3 campos da máquina (+0x10/+0x18/+0x20) e 10 campos do manager (+0x20..+0x68); factory `Start()` linhas 67–68.

## Contrato (resumo)

- **Estado 0**: checa `PazuCore.Utils.get_IsEditor`. Fora do editor → corpo principal direto. Em editor → porta do estado 1.
- **Estado 1**: porta `op_Equality` sobre um objeto static-chain (identidade não pinada, U6). Se o objeto é null → yield `Current=null`, próximo estado 1 (polling por frame). Se não é null → corpo principal.
- **Corpo principal**: atualiza `_currentSkillType` via `GetCurrentActiveChapterNameFromSkillType`; lê `GetUserSkillData`; `HasUnclaimedTask`/`HasUnclaimedGift` → `SetActive(_indication, …)`; se `IsSkillFinished` → mostra `_finalTextParent`/`_finalLevelIcon`, esconde `_xpTextParent`, retorna false; senão escreve textos (`_totalXpText`, `_xpTargetText` via ToString + chamadas virtuais) e `ShowProgress(_progressBar, 0.0, razão, 1.0, 0, 0)`; se `IsSkillLastDay` → mostra `_finalLevelIcon`, esconde `_skillLevelParent`, retorna false; senão escreve o texto do próximo dia em `_skillLevelText` e retorna false.
- **Término**: retorna false na 1ª chamada (fora do editor ou objeto não-null) ou na 2ª após um yield null.
- **Sink**: 12 sites `cbz` → `BL 0x1b88980` (`0x1d65408`, última instrução da janela). Semântica desconhecida (U1).

## Unknowns (14)

U1 sink `0x1b88980` (12 sites); U2 class-init `0x1b886e8` + GOT (3 sites); U3 guard `0x1b8885c` (4 sites); U4 write barrier `0x1b88694` (padrão); U5 corpos dos callees nomeados; U6 identidade do receptor do `op_Equality`; U7 identidades das 3 chamadas virtuais `blr x9` (slot `0x558`, padrão de setter de texto, não pinado); U8 significado do retorno de `GetCurrentActiveChapterNameFromSkillType` (armazenado num campo int — **não** afirmar que é string); U9 Dispose/Current/Reset não medidos; U10 factory `Start()` (alocação/.ctor); U11 T024/T025; U12 re-entrada após throw; U13 quem chama `Start()`/StartCoroutine; U14 significado do campo int `SkillData+0x28`.

## Divergências registradas

1. Specs dizem `libil2cpp.so` "404 on main" — **desatualizado**: está em `il2cpp_in/libil2cpp.so` (commit `d59ef7f3`). Usado só-leitura (cross-check de bytes); nunca executado.
2. `input_ref` da fila (`out/recon/il2cpp/libil2cpp.so`) ≠ caminho real (`il2cpp_in/libil2cpp.so`); o SHA confere, só o caminho está obsoleto.
3. **Correção cross-child**: o censo deste filho pinna `0x1ca6610` como `PazuCore.Utils.get_IsEditor` (token `0x060011c0`, mdi 4543) — idêntico ao pin do censo do 0200000d. Isso corrige o "Application.get_IsEditor" usado no contrato irmão 0200056f (que citava a prosa do 0200000d, não o censo dele); a correção está sendo aplicada neste run.
4. `global-metadata.dat` e `metadata_methods.jsonl` seguem ausentes da main; não dependidos.

## Gate pré-entrega

PASS — 136 endereços citados (todos instruções reais), 32 chamadas, taken 30/30 (RET `0x1d65404` separado), U1–U14 únicos, delta `0x4000` de 20 targets, `.so` cross-check OK, censo == desassembly linear.
