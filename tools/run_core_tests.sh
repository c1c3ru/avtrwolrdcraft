#!/usr/bin/env bash
# Run a fixed set of pure C# fixtures, independent of Unity's EditMode runner.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
project="$root/client/AvatarWorldClient"
version=$(awk '$1 == "m_EditorVersion:" {print $2}' "$project/ProjectSettings/ProjectVersion.txt")
data=${UNITY_DATA:-"$HOME/Unity/Hub/Editor/$version/Editor/Data"}
mono="$data/MonoBleedingEdge"
framework="$mono/lib/mono/4.5"
compilers=("$data"/DotNetSdk/sdk/*/Roslyn/bincore/csc.dll)
if [[ $# != 1 || -e "$1" || -L "$1" ]]; then
    echo "Informe um caminho novo para o XML de resultados." >&2
    exit 2
fi
if [[ ${#compilers[@]} != 1 || ! -f "${compilers[0]}" ]]; then
    echo "Verifique UNITY_DATA e o compilador Roslyn do Unity $version." >&2
    exit 2
fi
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cp "$data/Resources/PackageManager/BuiltInPackages/com.unity.ext.nunit/net472/unity-custom/nunit.framework.dll" "$work/"
fixtures=(
    AvatarAppearance AvatarEditHistory AvatarPass AvatarSpawnRules BasketballCourtState
    CameraPanMath CarMakerState CatalogSearch ChallengeBank ClothingPackGate
    ContextualAnimationRules DragIntentDetector DragPositionPipeline DropAreaQuery
    DropResolver DropTargetOrdering EconomyLogic HeldItemRules LiteracyChallengeService
    Loc LocalStoreService LocomotionStateMachine OfflinePhoneSession PackGate
    ProperIdleSelector SaveGate SceneCAPreview SceneMusicSession SceneSpeakerState
    SpineAnimationPicker TimeOfDayTint UndroppableAreaQuery
)
shopt -s globstar nullglob
sources=("$project"/Assets/Scripts/Core/**/*.cs)
for fixture in "${fixtures[@]}"; do
    sources+=("$project/Assets/Tests/EditMode/${fixture}Tests.cs")
done
"$data/DotNetSdk/dotnet" "${compilers[0]}" -nologo -nostdlib -langversion:latest \
    -r:"$framework/mscorlib.dll" -r:"$framework/System.dll" \
    -r:"$framework/System.Core.dll" -r:"$framework/System.Xml.dll" \
    -r:"$work/nunit.framework.dll" -out:"$work/core.exe" \
    "$root/tools/NUnitCore.cs" "${sources[@]}"
"$mono/bin/mono" "$work/core.exe" "$1"
