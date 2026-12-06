import json
from datetime import date
from pathlib import Path
from typing import Any

# Le chemin est calculé depuis ce fichier, pas depuis le dossier de lancement d'Uvicorn.
TEAMS_FOLDER = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "football"
    / "teams_data"
)


def get_teams_by_country(
    nom_pays: str
) -> list[dict[str, Any]]:
    """Renvoie les équipes du jeu dont le pays correspond."""
    country_folder = (TEAMS_FOLDER / nom_pays).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des équipes.
    try:
        country_folder.relative_to(TEAMS_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Pays introuvable")

    if not country_folder.is_dir():
        raise FileNotFoundError("Pays introuvable")

    matching_teams = []

    # Chaque équipe est stockée dans son propre dossier avec un fichier JSON.
    for team_path in sorted(country_folder.glob("*.json")):
        with team_path.open(encoding="utf-8") as file:
            team_data = json.load(file)

        matching_teams.append(team_data)

    return matching_teams
