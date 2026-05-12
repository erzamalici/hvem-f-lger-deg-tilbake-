import json
from pathlib import Path

following_path = Path(r"C:\Users\erzam\AppData\Local\Temp\2ab6fdcf-8c5f-41ee-82b0-b0269bd4f730_instagram-erzamalici-2026-05-12-nucxNALg.zip.730\connections\followers_and_following\following.json")
followers_path = Path(r"C:\Users\erzam\AppData\Local\Temp\37fafd25-cf2f-4b8f-8673-b894fb819885_instagram-erzamalici-2026-05-12-29zR0TUh.zip.885\connections\followers_and_following\followers_1.json")


def load_following(path: Path):
    """Parser FOLLOWING.json (formatet med relationships_following)."""
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if "relationships_following" not in data:
        raise ValueError("Forventet 'relationships_following' i following.json")

    usernames = []
    for entry in data["relationships_following"]:
        if "title" in entry and entry["title"]:
            usernames.append(entry["title"])
    return usernames


def load_followers(path: Path):
    """Parser FOLLOWERS_1.json (formatet med string_list_data -> value)."""
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    usernames = []
    for entry in data:
        if "string_list_data" in entry and entry["string_list_data"]:
            value = entry["string_list_data"][0].get("value")
            if value:
                usernames.append(value)
    return usernames


# Last inn data
following = load_following(following_path)
followers = load_followers(followers_path)

# Finn hvem som ikke følger tilbake
ikke_tilbake = [user for user in following if user not in followers]

# Print resultat
if ikke_tilbake:
    print("Følger ikke tilbake:")
    for user in ikke_tilbake:
        print("-", user)
else:
    print("Alle du følger, følger deg tilbake")


