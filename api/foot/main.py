from fastapi import FastAPI
import logging
import time
import os


# Ligues et équipes
from routers.leagues.league_by_country import router as league_country_router
from routers.teams.team_by_country import router as team_country_router

# Matchs
from routers.matches.match_by_league import router as match_league_router
from routers.matches.match_by_now import router as match_now_router
from routers.matches.match_by_period import router as match_period_router
from routers.matches.match_by_year import router as match_year_router

start = time.time()
logger = logging.getLogger(__name__)

app = FastAPI()

app.include_router(league_country_router)
app.include_router(team_country_router)

# La route statique précède la route dynamique /match/{league}.
app.include_router(match_now_router)
app.include_router(match_period_router)
app.include_router(match_year_router)
app.include_router(match_league_router)

@app.get("/")
async def read_root():
    return {"message": "Football API !!!  Tapez /docs après l'URL pour accéder au Swagger !"}

@app.on_event("startup")
async def startup_event():
    logger.info("Starting Football API...")
    logger.info(f"Startup time: {time.time() - start} seconds")
    
@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down Football API...")
    
    
if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)