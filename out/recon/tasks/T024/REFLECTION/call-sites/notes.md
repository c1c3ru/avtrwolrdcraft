# T024/REFLECTION/call-sites — notas

- **Censo produzido do zero** (nenhum inventário existia, como diz o acceptance).
  Universo recontado: 36.421 métodos Assembly-CSharp em `metadata_methods.jsonl`;
  35.830 extents em `method-extents.jsonl` (ambos conferem).
- **APIs de reflexão (lista fechada):** 91 métodos com `declaring_type` em
  `{System.Type, System.Activator, System.Reflection.*, System.RuntimeType}` e nome
  na lista do acceptance. 72 com vaddr; **19 com vaddr nulo** (indetectáveis por BL —
  gap listado em `result.json`: `System.Type.GetConstructors/GetEvent/GetEvents/
  GetField/GetFields/GetMethods/GetNestedType/GetProperties/GetInterfaces`,
  `System.Activator.CreateInstance`, `ConstructorInfo.Invoke`,
  `FieldInfo.GetValue/SetValue`, `MemberInfo.GetCustomAttributes` ×2,
  `MethodBase.GetParameters/Invoke`, `PropertyInfo.GetValue/SetValue`).
  `Invoke` de delegates e `GetValue`/`SetValue` de propriedades de jogo NÃO entram
  (não são os tipos de reflexão da lista).
- **Call sites: 11.078** por `BL` direto ao vaddr da API, com chamador atribuído:
  3.575 em métodos nomeados (1.399 chamadores distintos; 118 distintos em
  Assembly-CSharp) e **7.503 em 2.404 funções `.eh_frame` sem método nos metadados**.
- **O gap de atribuição e como foi fechado:** o bisect sobre inícios de método
  falhou em 7.503 sites (delta de até 0xD95B8C até o método anterior). Verificação:
  nenhum dos 7.503 está dentro de um extent Assembly-CSharp, e todos os 7.503 estão
  dentro de um intervalo FDE do `.eh_frame` (242.878 intervalos extraídos com
  `readelf --debug-dump=frames`, `shared/eh_frame_ranges.jsonl`; maior função
  contendo site: 0x2A80 bytes). Ou seja: são funções nativas/geradas reais (provável
  corpo de instanciação genérica / código Burst) sem entrada em
  `metadata_methods.jsonl` — o índice cobre 110.407 métodos com vaddr, o `.eh_frame`
  cobre 242.878 funções. A identidade dessas 2.404 funções (a qual método genérico
  pertencem) fica unknown — é o `T024/generic_sharing_correctness_unknown` na prática.
- **Distribuição por API (top):** `GetTypeFromHandle` 10.602 (o `typeof()` do C# —
  o grosso é código gerado, ex. `.cctor` de `LevelCharacterSkinsCAData` com 160
  sites); `GetMethod` 138; `CreateInstance` 72; `MethodBase.Invoke` 55;
  `GetConstructor` 54; `GetProperty` 41; `Assembly.Load` 19; `GetType` 4.
  Em Assembly-CSharp: 438 sites; `GetMethod` 4 (todos em
  `Game.Level.LevelValueProvider.GetValue`), `MethodBase.Invoke` 4 (idem),
  `CreateInstance` 0, `GetType` 0, `Assembly.Load` 0.
- **Alvo refletido:** `unknown` nos 11.078 sites. Motivo exato: análise estática de
  strings/argumentos (qual `Type`/`Method` é passado) não foi feita neste filho.
  Reflexão NÃO está descartada — o censo existe justamente para a resolução por item
  (Onda B).
- **Veredito proposto:** `accept-partial` — censo completo por `BL` direto + atribuição
  de chamador (método ou função `.eh_frame`); alvos refletidos e as 19 APIs de vaddr
  nulo ficam unknown documentados.
