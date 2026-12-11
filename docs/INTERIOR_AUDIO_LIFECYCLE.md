# Música dos interiores (#103)

## Escopo entregue

O cliente já lê `<chave>_music.json` e liga as caixas de som aos índices
de renderização exportados. Esta mudança fecha o ciclo de vida **do canal
global de música**: escolhe a primeira caixa ativa com clipe disponível,
respeita o campo `loop`, mantém a faixa global se só houver clipes ausentes
e restaura a faixa anterior e seu loop ao desligar a última caixa ou sair.
Se outra cena já mudou o canal, a antiga não desfaz a mudança. Manifesto
inválido de música não impede carregar o interior.

O cliente segue com um canal musical; não tenta simular mixagem simultânea
de caixas ou criar sons sem fonte. A preferência de música continua no
`BackgroundMusic`, e a opção de efeitos em `UiSound`, sem mudanças no
formato de preferências ou nos assets.

## Evidência e aceites restantes

- 58 manifestos versionados; 57 caixas com controle exportado. Todas as
  faixas referenciadas por essas caixas têm correspondência em
  `Resources/Sound/Music` na revisão de base.
- Os testes da sessão usam um canal falso; não contam como execução do
  Unity. A cabana não tem faixa de caixa mapeada: não atribuímos uma por
  semelhança.
- Em uma build instrumentada, conferir Home → cabine/cabana → mapa (fundo
  preservado), uma caixa com autoplay, a farmácia (ciclo), alternância de
  música sem afetar SFX e retorno sem trilha de interior vazando. Registrar
  versão do APK, aparelho e evidência de áudio.
- Inventariar e integrar ambiência e SFX de objetos/itens apenas com
  manifestação ou contrato confirmado. Validar volume/distância e mistura
  por fonte separadamente; o contrato estático de `GameSoundPlayer` não
  prova equivalência do canal global do cliente.
