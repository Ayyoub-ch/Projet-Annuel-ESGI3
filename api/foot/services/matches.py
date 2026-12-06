import json
from pathlib import Path
from typing import Any

# Le chemin est calculé depuis ce fichier, pas depuis le dossier de lancement d'Uvicorn.
MATCHES_FOLDER = (
    Path(__file__).resolve().parents[3]
    / "data"
    / "football"
    / "fixtures_data"
)

def get_matches_by_league(
    league: str,
) -> list[dict[str, Any]]:
    """Renvoie les matchs du jeu dont la série est entièrement dans la période."""
    league_folder = (MATCHES_FOLDER / league).resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des matchs.
    try:
        league_folder.relative_to(MATCHES_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Ligue introuvable")

    if not league_folder.is_dir():
        raise FileNotFoundError("Ligue introuvable")

    matching_matches = []

    # Chaque match est stocké dans son propre dossier avec un fichier JSON.
    for match_path in sorted(league_folder.glob("**/*.json")):
        with match_path.open(encoding="utf-8") as file:
            match_data = json.load(file)

        matching_matches.extend(match_data)

    return matching_matches


def get_matches_by_period(
    league: str,
    year1: int,
    year2: int,
) -> list[dict[str, Any]]:
    """Renvoie les matchs dont l'année est comprise entre les bornes incluses."""
    category_folder = next(
        (
            folder
            for folder in MATCHES_FOLDER.iterdir()
            if folder.is_dir() and folder.name.casefold() == league.casefold()
        ),
        None,
    )
    if category_folder is None:
        raise FileNotFoundError("Ligue introuvable")

    matching_matches = []
    for year in range(year1, year2 + 1):
        for match_path in sorted(category_folder.glob(f"*/{year}/*.json")):
            with match_path.open(encoding="utf-8") as file:
                match_data = json.load(file)

            if isinstance(match_data, list):
                if not all(isinstance(match, dict) for match in match_data):
                    raise ValueError(f"Le fichier {match_path} contient un match invalide.")
                matching_matches.extend(match_data)
            elif isinstance(match_data, dict):
                matching_matches.append(match_data)
            else:
                raise ValueError(f"Le fichier {match_path} ne contient pas de matchs valides.")

    return matching_matches


def get_matches_by_year(
    league: str,
    year: int
) -> list[dict[str, Any]]:
    """Renvoie tous les matchs présents dans le dossier de l'année demandée."""
    category_folder = next(
        (
            folder
            for folder in MATCHES_FOLDER.iterdir()
            if folder.is_dir() and folder.name.casefold() == league.casefold()
        ),
        None,
    )
    if category_folder is None:
        raise FileNotFoundError("Ligue introuvable")

    matching_matches = []
    for match_path in sorted(category_folder.glob(f"*/{year}/*.json")):
        with match_path.open(encoding="utf-8") as file:
            match_data = json.load(file)

        if isinstance(match_data, list):
            if not all(isinstance(match, dict) for match in match_data):
                raise ValueError(f"Le fichier {match_path} contient un match invalide.")
            matching_matches.extend(match_data)
        elif isinstance(match_data, dict):
            matching_matches.append(match_data)
        else:
            raise ValueError(f"Le fichier {match_path} ne contient pas de matchs valides.")

    return matching_matches


def get_matches_by_now(
) -> list[dict[str, Any]]:
    """Renvoie les matchs du jeu dont la date de début du tournoi est entièrement dans la date."""
    league_folder = (MATCHES_FOLDER / "Live_Matchs").resolve()

    # Empêche qu'un nom de jeu reçu dans l'URL sorte du dossier des matchs.
    try:
        league_folder.relative_to(MATCHES_FOLDER.resolve())
    except ValueError:
        raise FileNotFoundError("Ligue introuvable")

    if not league_folder.is_dir():
        raise FileNotFoundError("Ligue introuvable")

    matching_matches = []

    # Chaque match est stocké dans son propre dossier avec un fichier JSON.
    for match_path in sorted(league_folder.glob("*.json")):
        with match_path.open(encoding="utf-8") as file:
            match_data = json.load(file)

        if isinstance(match_data, list):
            if not all(isinstance(match, dict) for match in match_data):
                raise ValueError(f"Le fichier {match_path} contient un match invalide.")
            matching_matches.extend(match_data)
        elif isinstance(match_data, dict):
            matching_matches.append(match_data)
        else:
            raise ValueError(f"Le fichier {match_path} ne contient pas de matchs valides.")

    return matching_matches