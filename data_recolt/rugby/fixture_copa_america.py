
# ================================
# IMPORT DES BIBLIOTHÈQUES
# ================================
import requests    # Pour récupérer les données depuis l'API
import os          # Pour créer des dossiers et gérer les fichiers
import json        # Pour manipuler et sauvegarder les fichiers JSON
import time        # Pour respecter la limite de requêtes de l'API
import math
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ================================
# CONFIGURATION DES DOSSIERS
# ================================





copa_america_leagues = [9, 926, 805]
seasons = [2022,2023,2024]

# Dossier principal
DOSSIER_PRINCIPAL = "./data/football/fixtures_data/Copa America"



# ================================
# URL DE L'API JSON
# ================================
c=0
for copa_america_league in copa_america_leagues:
    for season in seasons:
        url_api= f"https://v3.football.api-sports.io/fixtures?season={season}&league={copa_america_league}"
        c+=1
        headers = {
            'x-apisports-key': "dc56c5bba70f6f222790a01874888304"
            }

# ================================
# RÉCUPÉRATION DES DONNÉES
# ================================

        try:

            response = requests.get(url_api, headers=headers, timeout=600)
            response.raise_for_status()  # Lève une erreur si problème réseau
            
            # Conversion de la réponse en JSON Python
            reponse_json = response.json()
            copa_america_leagues_data = reponse_json.get("response", [])
            print(f" {len(copa_america_leagues_data)} ligues Copa America recuperees depuis l'API")

            if c % 10 == 0:
                print("Pause d'une minute pour respecter la limite de l'API.")
                time.sleep(60)
            
        except requests.exceptions.RequestException as e:
            print(f" Erreur lors de la recuperation des donnees depuis l'API: {e}")
            exit(1)  # Quitte le script avec un code d'erreur
            
        # ================================
        # TRAITEMENT DE CHAQUE EQUIPE
        # ================================ 

        if not isinstance(copa_america_leagues_data, list):
            raise ValueError("La propriété 'response' de l'API n'est pas une liste.")

        matchs_metadata = []
        chemin_fichier_json = None
                
        for copa_america_league_data in copa_america_leagues_data:
            if not isinstance(copa_america_league_data, dict):
                print(f"Entrée de ligue ignorée car elle n'est pas un objet : {copa_america_league_data}")
                continue
            
            # Fixture
            fixture = copa_america_league_data.get("fixture")
            # Si la liste ne contient pas de dictionnaire alors on passe
            if not isinstance(fixture, dict):
                print(f"Entrée ignorée car elle ne contient pas d'objet 'league' : {copa_america_league_data}")
                continue
            
            id_fixture = fixture.get("id")
            referee_fixture = fixture.get("referee")
            timezone_fixture = fixture.get("timezone")
            
            date_heure_fixture = fixture.get("date")
            date_fixture = date_heure_fixture[0:10]
            heure_fixture = date_heure_fixture[11:19]
            
            timestamp_match = fixture.get("timestamp")
            timestamp_fixture =  math.floor(timestamp_match/60)
            
            # Périodes du match
            periods_fixture = fixture.get("periods")
            premiere_periode = periods_fixture.get("first")
            seconde_periode = periods_fixture.get("second")
            
            if isinstance(premiere_periode, int) and isinstance(seconde_periode, int):
                first = math.floor(premiere_periode/60)
                second = math.floor(seconde_periode/60)
            else:
                first = None
                second = None
            
            # Stade du match
            venue_fixture = fixture.get("venue")
            id_venue = venue_fixture.get("id")
            name_venue = venue_fixture.get("name")
            city_venue = venue_fixture.get("city")
            
            # Statut du match
            status_fixture = fixture.get("status")
            long_status = status_fixture.get("long")
            elapsed_status = status_fixture.get("elapsed")
            extra_status = status_fixture.get("extra")
            
            
            league = copa_america_league_data.get("league")
            if not isinstance(league, dict):
                print(f"Entrée ignorée car elle ne contient pas d'objet 'league' : {copa_america_league_data}")
                continue
            
            id_league = league.get("id")
            nom_league = league.get("name")
            pays_league = league.get("country")
            saison_league = league.get("season")
            round_league = league.get("round")
            standings_league = league.get("standings")
            
            
            teams = copa_america_league_data.get("teams")
            if not isinstance(teams, dict):
                print(f"Entrée ignorée car elle ne contient pas d'objet 'league' : {copa_america_league_data}")
                continue
            
            home = teams.get("home")
            id_home = home.get("id")
            nom_home = home.get("name")
            winner_home = home.get("winner")
            
            away = teams.get("away")
            id_away = away.get("id")
            nom_away= away.get("name")
            winner_away = away.get("winner")
            
            
            goals = copa_america_league_data.get("goals")
            if not isinstance(teams, dict):
                print(f"Entrée ignorée car elle ne contient pas d'objet 'league' : {copa_america_league_data}")
                continue
            
            goals_home = goals.get("home")
            goals_away = goals.get("away")
            
            
            score = copa_america_league_data.get("score")
            if not isinstance(teams, dict):
                print(f"Entrée ignorée car elle ne contient pas d'objet 'league' : {copa_america_league_data}")
                continue
            
            halftime = score.get("halftime")
            halftime_home = halftime.get("home")
            halftime_away = halftime.get("away")
            
            fulltime = score.get("fulltime")
            fulltime_home = fulltime.get("home")
            fulltime_away = fulltime.get("away")
            
            extratime = score.get("extratime")
            extratime_home = extratime.get("home")
            extratime_away = extratime.get("away")
            
            penalty=  score.get("penalty")
            penalty_home = penalty.get("home")
            penalty_away = penalty.get("away")
            
            nom_dossier = nom_league.replace("/", "_").replace(":", "_").replace(" ", "_")
            dossier_team = os.path.join(DOSSIER_PRINCIPAL, nom_dossier, str(saison_league))
            os.makedirs(dossier_team, exist_ok=True)

            chemin_fichier_json = os.path.join(dossier_team, f"{nom_dossier}.json")

            metadata = {
                "DONNEES GENERALES DU MATCH": {
                    "ID": id_fixture,
                    "ARBITRE": referee_fixture,
                    "ZONE": timezone_fixture,
                    "DATE": date_fixture,
                    "HEURE":heure_fixture,
                    "HORODATAGE": timestamp_fixture
                },
                "PERIODES": {
                    "PREMIERE PERIODE": first,
                    "DEUXIEME PERIODE": second,
                    
                },
                "STADE": {
                    "ID": id_venue,
                    "NOM": name_venue,
                    "VILLE": city_venue,
                },
                "STATUT": {
                    "RESULTAT": long_status,
                    "TEMPS ECOULE": elapsed_status,
                    "EXTRAT": extra_status
                },
                "LIGUE": {
                    "ID": id_league,
                    "NOM": nom_league,
                    "PAYS": pays_league,
                    "SAISON": saison_league,
                    "TOUR": round_league,
                    "CLASSEMENT EXISTANT": standings_league
                },
                "EQUIPES": {
                    "LOCAUX": {
                        "ID": id_home,
                        "NOM": nom_home,
                        "VAINQUEUR": winner_home,
                    },
                    "VISITEURS": {
                        "ID": id_away,
                        "NOM": nom_away,
                        "VAINQUEUR": winner_away,
                    },
                },
                "BUTS": {
                    "LOCAUX": goals_home,
                    "VISITEURS": goals_away,
                },
                "SCORES": {
                    "MI-TEMPS": {
                        "LOCAUX": halftime_home,
                        "VISITEURS": halftime_away,
                    },
                    "TEMPS PLEIN": {
                        "LOCAUX": fulltime_home,
                        "VISITEURS": fulltime_away,
                    },
                    "EXTRA": {
                        "LOCAUX": extratime_home,
                        "VISITEURS": extratime_away,
                    },
                    "PENALTY": {
                        "LOCAUX": penalty_home,
                        "VISITEURS": penalty_away,
                    },
                }
            }
            matchs_metadata.append(metadata)
            
        if matchs_metadata:
            try:
                with open(chemin_fichier_json, "w", encoding="utf-8") as f:
                    json.dump(matchs_metadata, f, ensure_ascii=False, indent=4)
                print(
                    f"{len(matchs_metadata)} matchs de la ligue '{nom_league}' "
                    f"(SAISON {season}) (ID {copa_america_league}) sauvegardés dans "
                    f"'{chemin_fichier_json}'"
                )
            except OSError as e:
                print(f"Erreur lors de la sauvegarde de la ligue '{copa_america_league}' : {e}")