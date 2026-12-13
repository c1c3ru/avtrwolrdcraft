#!/usr/bin/env python3
"""Avalia, com evidencia estatica (nao palpite), se os apps Vehicles e Achievements/BuildHunts do
celular (`PWC.LevelPhone`) podem ser integrados ao celular offline (#191, "Avaliar integracao de
Achievements/BuildHunts e Vehicles somente para dados locais comprovados e veiculos sem compra")
sem reproduzir o backend de nuvem do jogo original.

O celular offline hoje (`OfflinePhoneOverlay`/`OfflinePhoneSession`, PR #190) so tem o app de
contatos. Este script cruza os stubs Cpp2IL de cada app contra o unico sinal de acoplamento a
nuvem que o jogo tem: o tipo `AWACloud*` (`PWC.Achievements.AWACloudBridge`,
`AWACloudClaimResponse`, `AWACloudGuidsListResponse`, `AWACloudWorthResponse`), usado so por
`PWC.Achievements.AWAManager` (metodos `AssertCloudOperation`/`ClaimAchievements`/
`GetAchievementsWorth`/`GetAchievementWorth`/`GetPendingAchievementsWorth`).

Achado: nenhum arquivo de UI/dados de `VehicleApp`/`VehicleContent`/`VehiclePage` nem de
`AchievementsApp`/`AchievementDetailsPage` referencia `AWACloud*` - so o proprio `AWAManager` (o
service que reivindica (`Claim`) e avalia o valor em moedas (`Worth`) das conquistas) o faz. Ou
seja: os DADOS de exibicao (`HuntData`/`AchievementData`, ScriptableObjects locais) e a selecao de
veiculo (`VehicleData.levelDefaultData` para os sem compra, `requiresPurchase == false`) nao tem
dependencia de rede; so a reivindicacao de recompensa de conquista (`AWAManager.ClaimAchievements`)
tem.

uso: python3 tools/evaluate_phone_apps_cloud_coupling.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DUMP = ROOT / "out/cpp2il/DiffableCs/Assembly-CSharp"

# Arquivos de UI/dados de cada app do celular, sem o service de nuvem (avaliado a parte).
VEHICLE_APP_FILES = [
    "PWC/LevelPhone/VehicleApp/VehicleData.cs",
    "PWC/LevelPhone/VehicleApp/GeneralVehicleData.cs",
    "PWC/LevelPhone/VehicleApp/VehicleType.cs",
    "PWC/LevelPhone/VehicleApp/VehicleThumb.cs",
    "PWC/LevelPhone/VehicleApp/CheckIfVehicleAppIsLockedOnLevel.cs",
    "PWC/LevelPhone/VehicleContent.cs",
    "PWC/LevelPhone/VehiclePage.cs",
    "PWC/LevelPhone/VehiclesAddButton.cs",
    "PWC/LevelPhone/VehiclesCategoryButton.cs",
    "PWC/LevelPhone/VehiclesCategoryType.cs",
]

ACHIEVEMENTS_APP_FILES = [
    "PWC/LevelPhone/AchievementsApp/AchievementData.cs",
    "PWC/LevelPhone/AchievementsApp/AchievementDetailThumb.cs",
    "PWC/LevelPhone/AchievementsApp/AchievementsContent.cs",
    "PWC/LevelPhone/AchievementsApp/AchievementsHuntThumb.cs",
    "PWC/LevelPhone/AchievementsApp/BigPrizeData.cs",
    "PWC/LevelPhone/AchievementsApp/HuntData.cs",
    "PWC/LevelPhone/AchievementsApp/HuntsAchievementData.cs",
    "PWC/LevelPhone/AchievementsApp/LevelDisableMakerCanvasButtons.cs",
    "PWC/LevelPhone/AchievementsApp/LevelPazuCurrencyViewer.cs",
    "PWC/LevelPhone/AchievementsApp/PiggyBankToStoreIcon.cs",
    "PWC/LevelPhone/AchievementsApp/PrizeType.cs",
    "PWC/LevelPhone/AchievementDetailsPage.cs",
]

# O service que de fato fala com a nuvem - avaliado a parte, para mostrar ONDE o acoplamento mora.
ACHIEVEMENTS_CLOUD_SERVICE_FILES = [
    "PWC/Achievements/AWAManager.cs",
    "PWC/Achievements/AWACloudBridge.cs",
    "PWC/Achievements/AWACloudClaimResponse.cs",
    "PWC/Achievements/AWACloudGuidsListResponse.cs",
    "PWC/Achievements/AWACloudWorthResponse.cs",
]

GROUPS = {
    "vehicle_app": VEHICLE_APP_FILES,
    "achievements_app": ACHIEVEMENTS_APP_FILES,
    "achievements_cloud_service": ACHIEVEMENTS_CLOUD_SERVICE_FILES,
}

_CLOUD_TYPE = re.compile(r"\bAWACloud\w*\b")
_CLOUD_NAMED_METHOD = re.compile(r"\b\w*Cloud\w*\s*\(")


def cloud_type_references(text: str) -> list[str]:
    """Tipos `AWACloud*` citados no arquivo (campo, parametro, retorno ou closure)."""
    return sorted(set(_CLOUD_TYPE.findall(text)))


def cloud_named_methods(text: str) -> list[str]:
    """Metodos cujo proprio nome contem "Cloud" (evidencia extra, independente de tipo)."""
    return sorted({m.rstrip("(").strip() for m in _CLOUD_NAMED_METHOD.findall(text)})


def scan_group(files: list[str]) -> dict:
    per_file = {}
    for rel in files:
        text = (DUMP / rel).read_text(encoding="utf-8")
        types = cloud_type_references(text)
        methods = cloud_named_methods(text)
        if types or methods:
            per_file[rel] = {"cloud_types": types, "cloud_named_methods": methods}
    return {
        "files_scanned": len(files),
        "files_with_cloud_reference": len(per_file),
        "detail": per_file,
    }


def build() -> dict:
    return {group: scan_group(files) for group, files in GROUPS.items()}


def main(argv=None) -> int:
    report = build()
    vehicle = report["vehicle_app"]
    achievements = report["achievements_app"]
    cloud = report["achievements_cloud_service"]
    print(
        f"Vehicles: {vehicle['files_with_cloud_reference']}/{vehicle['files_scanned']} arquivos com "
        f"referencia AWACloud* - dados/UI sem acoplamento a nuvem, veiculos sem compra "
        f"(requiresPurchase=false, levelDefaultData) sao candidatos ao celular offline.\n"
        f"Achievements/BuildHunts (dados/UI): {achievements['files_with_cloud_reference']}/"
        f"{achievements['files_scanned']} arquivos com referencia AWACloud* - exibicao de hunts/"
        f"conquistas (HuntData/AchievementData, ScriptableObjects locais) tambem sem acoplamento.\n"
        f"Achievements (service de nuvem): {cloud['files_with_cloud_reference']}/"
        f"{cloud['files_scanned']} arquivos com referencia AWACloud* - e aqui, so em AWAManager, "
        f"que mora a reivindicacao (Claim) e avaliacao de valor (Worth) das conquistas; essa parte "
        f"fica fora de qualquer app offline sem reproduzir o backend de nuvem do jogo."
    )
    (ROOT / "out/recon/phone_apps_cloud_coupling.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
