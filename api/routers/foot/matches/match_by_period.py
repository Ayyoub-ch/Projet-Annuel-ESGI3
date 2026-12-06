import json

from fastapi import APIRouter, HTTPException, Response

from services.foot.matches import get_matches_by_period


router = APIRouter(prefix="/foot/match", tags=["foot"])


@router.get("/{league}/period")
def download_matches_by_period(
    league: str,
    year1: int,
    year2: int,
):
    """Renvoie tous les matchs compris entre les deux années incluses.
    \nLigue : Sans Espace + Avec Majuscule pour chaque Mot
    \nAnnées au format : YYYY"""
    if year1 > year2:
        raise HTTPException(
            status_code=422,
            detail="year1 doit être inférieur ou égal à year2",
        )

    try:
        matches = get_matches_by_period(league, year1, year2)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Ligue introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"matchs_{league}_{year1}__to__{year2}.json"

    return Response(
        content=json.dumps(matches, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
