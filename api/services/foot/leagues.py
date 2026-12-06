import json
from datetime import date
from pathlib import Path
from typing import Any

# Le chemin est calculé depuis ce fichier, pas depuis le dossier de lancement d'Uvicorn.
LEAGUES_FOLDER = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "football"
    / "leagues_data"
)


def get_leagues_by_country(
    nom_pays: str
) -> list[dict[str, Any]]:
    """Renvoie les ligues du jeu dont le pays correspond."""
    country_folder = (LEAGUES_FOLDER / nom_pays).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des ligues.
    try:
        country_folder.relative_to(LEAGUES_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Pays introuvable")

    if not country_folder.is_dir():
        raise FileNotFoundError("Pays introuvable")

    matching_leagues = []

    # Chaque ligue est stockée dans son propre dossier avec un fichier JSON.
    for league_path in sorted(country_folder.glob("*.json")):
        with league_path.open(encoding="utf-8") as file:
            league_data = json.load(file)

        matching_leagues.append(league_data)

    return matching_leagues
