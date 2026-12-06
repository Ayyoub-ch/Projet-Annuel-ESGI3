import json

from fastapi import APIRouter, HTTPException, Response

from services.foot.matches import get_matches_by_year


router = APIRouter(prefix="/foot/match", tags=["foot"])


@router.get("/{league}/year")
def download_matches_by_year(
    league: str,
    year: int,
):
    """Renvoie les matchs de la ligue pour l'année demandée."""
    try:
        matches = get_matches_by_year(league, year)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Ligue introuvable")

    # Remplace les caractères qui ne conviennent pas à un nom de fichier.
    filename = f"matchs_{league}_{year}.json"

    return Response(
        content=json.dumps(matches, ensure_ascii=False, indent=2),
        media_type="application/json",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
