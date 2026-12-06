import json
from datetime import date

from fastapi import APIRouter, HTTPException, Response

from services.foot.leagues import get_leagues_by_country


router = APIRouter(prefix="/foot/league", tags=["foot"])


@router.get("/{nom_pays}/pays")
def download_get_leagues_by_country(
    nom_pays: str
):
    """Renvoie toutes les ligues d'un pays donné.
    \nPays : Sans Espace + Avec Majuscule pour chaque Mot + Sans Accent + En anglais
    """
    try:
        leagues = get_leagues_by_country(nom_pays)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Pays introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"ligues_{nom_pays}.json"

    return Response(
        content=json.dumps(leagues, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
