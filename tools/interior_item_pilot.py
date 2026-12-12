"""Seleção revisada de sprites filhos para o drag básico da cabin (#104)."""
from collections import defaultdict

# goId do LevelItem -> (nome do filho, sprite, x, y).
# Fonte: out/recon/missing_items_cause*.json; veja docs/CABIN_ITEM_DRAG_PILOT.md.
_CABIN = {
    914: ("Sprite", "resources_126519_Food_Spaghetti_Box", 35.88, -4.115),
    979: ("Sprite", "resources_180559_Food_Snackbar_01_Box", -49.37, -3.885),
}


def renderer_key(row: dict) -> tuple:
    return row["go"], row["sprite"].removesuffix(".png"), round(row["x"], 4), round(row["y"], 4)


def resolve(key: str, renderers: list[dict], reserved=()) -> dict[int, int]:
    """Não adivinha se a extração mudar; falha antes de marcar um sprite errado."""
    if key != "cabin":
        return {}
    by_key = defaultdict(list)
    for i, row in enumerate(renderers):
        by_key[renderer_key(row)].append(i)
    taken = set(reserved)
    result = {}
    for item_id, identity in _CABIN.items():
        matches = by_key.get(identity, [])
        if len(matches) != 1:
            raise ValueError(f"{key}: piloto {item_id} exige um renderer único, obteve {len(matches)}")
        i = matches[0]
        if i in taken or renderers[i]["color"][3] <= 0:
            raise ValueError(f"{key}: renderer {i} do piloto {item_id} ocupado ou invisível")
        taken.add(i)
        result[item_id] = i
    return result
