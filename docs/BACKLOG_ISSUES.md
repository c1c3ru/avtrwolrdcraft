# Backlog consolidado de 13/12/2026

Base [dc3048132](https://github.com/c1c3ru/avtrwolrdcraft/commit/dc30481322c9179d775ed23411591030843c4100), após os merges de #205, #207 e #206. Inclui a correção local do inventário da #106 e o executor NUnit local. A [#95](https://github.com/c1c3ru/avtrwolrdcraft/issues/95) coordena as outras 13 issues. As referências a PRs em revisão nas descrições antigas foram confrontadas com o histórico da main. Nenhum aceite de aparelho foi registrado nesta rodada.

## 1. Entrega e validação compartilhada

| Ordem | Issue | Evidência obtida | Próximo critério de aceite |
|---|---|---|---|
| P0 | [#108](https://github.com/c1c3ru/avtrwolrdcraft/issues/108) Catálogos e Android | #183 integrado. Sete testes CatalogSearch passaram no NUnit independente. ProjectSetup.BuildAndroidSideBySide configura Avatar World (teste), com.c1c3ru.avatarworldoffline.sbs, API 26 e BuildOptions.None. Os quatro testes do verificador passaram. | Executar EditMode e PlayMode no editor licenciado. Conferir XML, build, assinatura, ARM64, manifesto, hashes e instalação lado a lado conforme [roteiro](https://github.com/c1c3ru/avtrwolrdcraft/blob/dc30481322c9179d775ed23411591030843c4100/docs/ANDROID_CATALOG_EVIDENCE.md). Testar abas, filtros, paginação, detalhes, idioma e retorno. |
| P1 | [#185](https://github.com/c1c3ru/avtrwolrdcraft/issues/185) Navegação | #181 integrado, 29 testes de contratos passaram. | Em aparelho com 1.230, registrar disponibilidade de link e destino real, ou fluxo manual de ida e volta pelo mapa. Guardar evidências de entrada e retorno segundo [roteiro](https://github.com/c1c3ru/avtrwolrdcraft/blob/dc30481322c9179d775ed23411591030843c4100/docs/CABIN_PILOT_ACCEPTANCE.md). |
| P1 | [#109](https://github.com/c1c3ru/avtrwolrdcraft/issues/109) Regressão | #182 integrado, seis testes do comparador passaram. Matriz abaixo. | Automatizar a matriz em CI. Calibrar capturas repetidas, máscaras e regiões antes de definir limites. Medir falhas de I/O, assets ausentes, interrupções, múltiplos toques, relógio, memória e tempo de quadro. Exigir reprodução independente e seis dimensões validadas por cenário. |

**Bloqueios comuns.** O Unity 6000.6.6f1 encerrou o EditMode com código 198 por falta de licença válida. O ADB não listou aparelhos. Sem XML do editor, APK novo ou evidência Android. Quando os dois recursos estiverem disponíveis, usar a mesma revisão e aparelho para #108, #185 e a sessão abaixo. Registrar build, resolução, versão, modo avião e evidências por issue. Não usar o par local 1.227 como se fosse a referência 1.230.

## 2. Sessão de validação por cenário

| Issue | Entrega ou verificação local | O que falta validar |
|---|---|---|
| [#191](https://github.com/c1c3ru/avtrwolrdcraft/issues/191) Celular | #190 integrado. Seis OfflinePhoneSessionTests passaram. | Cabana e padaria, abrir e voltar, paginação, lista vazia, idioma, isolamento do save e contatos. Separar apps locais verificáveis de ações dependentes de serviço externo. |
| [#101](https://github.com/c1c3ru/avtrwolrdcraft/issues/101) Falas | #184 integrado. O [piloto](https://github.com/c1c3ru/avtrwolrdcraft/blob/dc30481322c9179d775ed23411591030843c4100/docs/AVATAR_SPEECH_PILOT.md) já cobre seleção e balão para o adulto controlado. Oito testes de dados passaram. | Conferir alvo, fechamento, troca de cena e descarte de menus no editor e aparelho. Registrar limites de seleção entre personagens e conteúdo dinâmico. |
| [#197](https://github.com/c1c3ru/avtrwolrdcraft/issues/197) Comportamento | #196 integrado. Três SceneCAPreviewTests e 17 testes Python passaram. Os 28 handlers antes sem correspondência por nome têm referências nos dados testados. | Validar as duas prévias, cancelamento e ausência de mutação do save. Verificar separadamente interação com objetos, elegibilidade, transições e variantes. |
| [#199](https://github.com/c1c3ru/avtrwolrdcraft/issues/199) Itens | #198 integrado. O teste da cabana confirma 92/134 itens após as caixas 914 e 979. | Repetir a análise completa com os arquivos de cena. Validar arrasto, soltura, câmera e ordem visual. Documentar os 42 restantes, incluindo grupos, sobreposições e filtros noturnos. |
| [#189](https://github.com/c1c3ru/avtrwolrdcraft/issues/189) Áudio | #188 integrado. Seis testes da sessão e seis do estado dos alto-falantes passaram. Duas classes Python bloqueadas. | Conferir retorno ao mapa, autoplay, farmácia, ausência de trilha na cabana e volumes independentes. Registrar fontes ainda sem proveniência. |
| [#203](https://github.com/c1c3ru/avtrwolrdcraft/issues/203) NPCs e aparência | #202 integrado. Quinze testes Python passaram. | Executar InteriorNpcPlayTests, conferir NPC 100004 e estado do jogador, memória, crianças, pets, veículos e persistência entre cenas. Acompanhar os 187 IDs de roupas pendentes aqui, sem duplicá-los na #107. |

**Dados ausentes.** Para #189 faltou primeiro `out/scene-extract/level5_world.json` em duas classes. Para #199 faltou primeiro `out/scene-extract/level80.inspect.json`. Recuperar o conjunto de exports da revisão correspondente e repetir as três classes indicadas na matriz. Outros arquivos podem faltar após esses primeiros erros. A #197 usou o inventário local `out/avatar-spine-inventory.json` com SHA-256 `3b21ff4f9d11ab99df7bba25f66ba1eee51a6dabe14058f04319b3b7d28dc15e`.

## 3. Dados, persistência e cobertura

- **[#106](https://github.com/c1c3ru/avtrwolrdcraft/issues/106) e [#97](https://github.com/c1c3ru/avtrwolrdcraft/issues/97).** A fila contém 254 índices de cena T015 distintos. Os 58 contratos em reports/parity/scenarios têm 58 índices distintos, restando 196 sem contrato. A chave do catálogo usa outra numeração. Por exemplo, a chave 7 da cabana corresponde ao índice 15. O classificador corrigido encontra 58 chaves de 229 valores LevelType, deixando **171** sem chave, antes reportados como 175. São 17 variantes e 154 outros valores. O [relatório por grupo](../out/recon/uncovered_scenes_classification.json) e o [cruzamento de avatares](../out/recon/uncovered_scenes_avatar_classification.json) mostram 112 com registro de avatar, 52 mapas vazios e sete sem mapa. Essas categorias não determinam quais cenas são jogáveis. Falta reconciliar individualmente as 196 cenas, referências externas, controles, mídias, formatos de save, proveniência e dependências de servidor. #192 e #194 integrados. T015 tem 254 filhos concluídos e o pai ainda pendente.
- **[#107](https://github.com/c1c3ru/avtrwolrdcraft/issues/107).** Passaram 14 LocalStoreServiceTests, cinco SaveGateTests e sete AvatarPassTests. Falta validar armazenamento real, migração, corrupção e recuperação, reentrada, atomicidade, resgate duplicado e relógio alterado. Manter aqui as regras de progresso, saldo, eventos, feriados e reset. Aparência dos drops fica em #203. Login, nuvem, multiplayer e pagamentos reais ficam fora do escopo offline.
- **[#187](https://github.com/c1c3ru/avtrwolrdcraft/issues/187).** #186 integrado. Revisão 2288 com 928 tarefas únicas, 723 done, 173 pending, 20 blocked_external, 11 ready e uma rejected. T026 tem 353 done e 96 pending. Os 352 concluídos sem responsável têm claim com ID e SHA-256 conferidos, 350 com worker e dois sem. Preservar autoria em aberto até obter registro de atribuição. A [auditoria 2087](AUDITORIA_T026_2087.md) cobre 173 desses casos. Manter os 106 aceites e os [20 bloqueios de T020](AUDITORIA_T020_2210.md). Restam dez pendências T023 e dez T024, revisão independente e nova validação da fila. HomePlay continua rejeitado. A aprovação dos testes do validador não certifica os dados da fila.

## Evidência e reprodução

Na cópia isolada da main, 246 casos NUnit passaram em 32 arquivos de teste C# independentes do motor. O [XML local](../out/qa-core-dc3048132.xml) identifica cada caso. O executor usa Roslyn, Mono e NUnit da instalação Linux do Unity. Requer um caminho de saída novo. Em cópia descartável, a alteração de uma expectativa produziu 245/246 e saída 1. A tentativa de sobrescrever um XML existente retornou 2.

```bash
bash tools/run_core_tests.sh /tmp/core-novo.xml
PYTHONPATH=tools python3 -B -m unittest test_classify_uncovered_scenes test_classify_uncovered_scene_avatars
```

Para repetir cada linha Python, usar os módulos indicados após `python3 -B -m unittest`, com `PYTHONPATH=tools`. Usar o ambiente do projeto e os dados de teste locais. A matriz conta 250 casos executados com sucesso. Três falhas de preparação impedem o aceite das duas suítes afetadas. Os testes dessas classes não entram nos 250.

| Issue | Casos Python aprovados | Módulos | Classes bloqueadas em setUpClass |
|---|---:|---|---|
| [#97](https://github.com/c1c3ru/avtrwolrdcraft/issues/97) | 24 | `test_recon_json_converter_contract`, `test_recon_remote_config_contract`, `test_classify_t015_objects`, `test_compare_speech_and_framework_languages` | — |
| [#101](https://github.com/c1c3ru/avtrwolrdcraft/issues/101) | 8 | `test_parse_avatar_speech`, `test_export_avatar_speech_unity` | — |
| [#106](https://github.com/c1c3ru/avtrwolrdcraft/issues/106) | 22 | `test_classify_uncovered_scenes`, `test_classify_uncovered_scene_avatars` | — |
| [#107](https://github.com/c1c3ru/avtrwolrdcraft/issues/107) | 5 | `test_classify_missing_drop_pieces` | — |
| [#108](https://github.com/c1c3ru/avtrwolrdcraft/issues/108) | 4 | `test_verify_android_sbs` | — |
| [#109](https://github.com/c1c3ru/avtrwolrdcraft/issues/109) | 6 | `test_parity_visual_compare` | — |
| [#185](https://github.com/c1c3ru/avtrwolrdcraft/issues/185) | 29 | `test_parity_scenarios`, `test_scenario_contract`, `test_export_scenario_contract` | — |
| [#187](https://github.com/c1c3ru/avtrwolrdcraft/issues/187) | 50 | `test_recon_queue`, `test_recon_contract` | — |
| [#189](https://github.com/c1c3ru/avtrwolrdcraft/issues/189) | 29 | `test_export_scene_music`, `test_scene_music_controls`, `test_scene_music_match`, `test_scene_speaker_music` | test_scene_music_controls.RealControlTests, test_scene_speaker_music.RealData |
| [#197](https://github.com/c1c3ru/avtrwolrdcraft/issues/197) | 17 | `test_export_scene_ca_instances` | — |
| [#199](https://github.com/c1c3ru/avtrwolrdcraft/issues/199) | 41 | `test_interior_item_pilot`, `test_classify_missing_items`, `test_classify_missing_items_cause`, `test_classify_unique_missing_items` | test_classify_missing_items_cause.RealData |
| [#203](https://github.com/c1c3ru/avtrwolrdcraft/issues/203) | 15 | `test_build_npc_looks`, `test_merge_kind_npcs` | — |
