
# ================================
# IMPORT DES BIBLIOTHÈQUES
# ================================
import requests    # Pour récupérer les données depuis l'API
import os          # Pour créer des dossiers et gérer les fichiers
import json        # Pour manipuler et sauvegarder les fichiers JSON
import time        # Pour respecter la limite de requêtes de l'API
import sys

sys.stdout.reconfigure(encoding="utf-8")

# ================================
# CONFIGURATION DES DOSSIERS
# ================================



# Dossier principal
DOSSIER_PRINCIPAL = "./data/rugby/teams_data"

Pays = {
    "France": [ 
        { "id": 330121, "name": "France" }, 
        { "id": 387989, "name": "France Women" }, 
        { "id": 359906, "name": "France Sevens" }, 
        { "id": 371820, "name": "France Sevens Women" }, 
        { "id": 382883, "name": "France U20" } 
    ],
    "Afrique du Sud": [ 
        { "id": 398201, "name": "Afrique du Sud" }, 
        { "id": 504576, "name": "Afrique du Sud Sevens" }, 
        { "id": 553934, "name": "Afrique du Sud Sevens Women" }, 
        { "id": 554785, "name": "Afrique du Sud B" }, 
        { "id": 565848, "name": "Afrique du Sud Women" }, 
        { "id": 582868, "name": "Afrique du Sud U20" } 
    ],
    "Nouvelle-Zélande": [
        {"id": 322462, "name": "Nouvelle-Zélande Sevens"},
        {"id": 396499, "name": "Nouvelle-Zélande"},
        {"id": 405009, "name": "Nouvelle-Zélande Women"},
        {"id": 513937, "name": "Nouvelle-Zélande Sevens Women"},
        {"id": 582017, "name": "Nouvelle-Zélande U20"},
    ],
    "Angleterre": [
        {"id": 288422, "name": "New England Free Jacks"},
        {"id": 329270, "name": "Angleterre"},
        {"id": 359055, "name": "Angleterre Sevens"},
        {"id": 370969, "name": "Angleterre Sevens Women"},
        {"id": 382032, "name": "Angleterre U20"},
        {"id": 387138, "name": "Angleterre Women"},
    ],
    "Australie": [
        {"id": 317356, "name": "Australie Sevens"},
        {"id": 393095, "name": "Australie"},
        {"id": 401605, "name": "Australie Women"},
        {"id": 507129, "name": "Australie Sevens Women"},
        {"id": 578613, "name": "Australie U20"},
        {"id": 623716, "name": "Australie B"},
    ],
    "Pays de Galles": [
        {"id": 333525, "name": "Pays de Galles"},
        {"id": 368416, "name": "Pays de Galles Sevens"},
        {"id": 386287, "name": "Pays de Galles U20"},
        {"id": 391393, "name": "Pays de Galles Women"},
    ],
    "Écosse": [
        {"id": 332674, "name": "Écosse"},
        {"id": 376926, "name": "Écosse Sevens Women"},
        {"id": 385436, "name": "Écosse U20"},
        {"id": 390542, "name": "Écosse Women"},
        {"id": 551381, "name": "Écosse Sevens"},
    ],
    "Irlande": [
        {"id": 330972, "name": "Irlande"},
        {"id": 362459, "name": "Irlande Sevens"},
        {"id": 372671, "name": "Irlande Sevens Women"},
        {"id": 383734, "name": "Irlande U20"},
        {"id": 388840, "name": "Irlande Women"},
    ],
}


# ================================
# URL DE L'API JSON
# ================================
headers = {
    "x-rapidapi-key": "87aeaad7-72b0-4bfe-a0cc-6cbb07aea910"
}

for country, teams in Pays.items():
    for team in teams:
        team_id = team["id"]
        team_name = team["name"]
        url_api = (
            f"https://rugby.highlightly.net/teams/statistics/{team_id}"
            "?fromDate=2019-01-01"
        )

# ================================
# RÉCUPÉRATION DES DONNÉES
# ================================

        try:

            response = requests.get(url_api, headers=headers, timeout=600)
            response.raise_for_status()  # Lève une erreur si problème réseau
            
            # Conversion de la réponse en JSON Python
            reponse_json = response.json()
            teams_data = reponse_json
            print(f" {len(teams_data)} equipes recuperees depuis l'API")

            # if c % 10 == 0:
            #     print("Pause d'une minute pour respecter la limite de l'API.")
            #     time.sleep(60)
            
        except requests.exceptions.RequestException as e:
            print(f" Erreur lors de la recuperation des donnees depuis l'API: {e}")
            exit(1)  # Quitte le script avec un code d'erreur
            
        # ================================
        # TRAITEMENT DE CHAQUE EQUIPE
        # ================================ 
        for team_data in teams_data:
        
            total = team_data.get("total")
            
            parties = total.get("games", {})
            parties_jouees = parties.get("played", 0)
            parties_gagnees = parties.get("won", 0)
            matches_nuls = parties.get("draw", 0)
            parties_perdues = parties.get("lost", 0)
            
            points = total.get("points", {})
            points_marques = points.get("scored", 0)
            points_encaisses = points.get("received", 0)
            
            home = team_data.get("home", {})
            
            home_parties = home.get("games", {})
            home_parties_jouees = home_parties.get("played", 0)
            home_parties_gagnees = home_parties.get("won", 0)
            home_matches_nuls = home_parties.get("draw", 0)
            home_parties_perdues = home_parties.get("lost", 0)
            
            home_points = home.get("points", {})
            home_points_marques = home_points.get("scored", 0)
            home_points_encaisses = home_points.get("received", 0)
            
            away = team_data.get("away", {})
            
            away_parties = away.get("games", {})
            away_parties_jouees = away_parties.get("played", 0)
            away_parties_gagnees = away_parties.get("won", 0)
            away_matches_nuls = away_parties.get("draw", 0)
            away_parties_perdues = away_parties.get("lost", 0)

            away_points = away.get("points", {})
            away_points_marques = away_points.get("scored", 0)
            away_points_encaisses = away_points.get("received", 0)
            
            league_id = team_data.get("leagueId")
            nom_league = team_data.get("leagueName")
            saison = team_data.get("season")

            pays_team = country
            dossier_team = os.path.join(DOSSIER_PRINCIPAL, pays_team)
            os.makedirs(dossier_team, exist_ok=True)

            nom_dossier = team_name
            chemin_fichier_json = os.path.join(dossier_team, f"{nom_dossier}.json")

            metadata = {
                "DONNEES GENERALES DES STATISTIQUES DE L'EQUIPE": {
                    "PARTIES": {
                        "PARTIES JOUÉES": parties_jouees,
                        "PARTIES GAGNÉES": parties_gagnees,
                        "PARTIES NULLES": matches_nuls,
                        "PARTIES PERDUES": parties_perdues
                    },
                    "POINTS": {
                        "POINTS MARQUÉS": points_marques,
                        "POINTS ENCAISSÉS": points_encaisses
                    },
                    "A DOMICILE": {
                    "PARTIES À DOMICILE": {
                        "PARTIES JOUÉES": home_parties_jouees,
                        "PARTIES GAGNÉES": home_parties_gagnees,
                        "PARTIES NULLES": home_matches_nuls,
                        "PARTIES PERDUES": home_parties_perdues
                    },
                    "POINTS À DOMICILE": {
                        "POINTS MARQUÉS": home_points_marques,
                        "POINTS ENCAISSÉS": home_points_encaisses
                    },
                },
                    "A L'EXTÉRIEUR": {
                    "PARTIES À L'EXTÉRIEUR": {
                        "PARTIES JOUÉES": away_parties_jouees,
                        "PARTIES GAGNÉES": away_parties_gagnees,
                        "PARTIES NULLES": away_matches_nuls,
                        "PARTIES PERDUES": away_parties_perdues
                    },
                    "POINTS À L'EXTÉRIEUR": {
                        "POINTS MARQUÉS": away_points_marques,
                        "POINTS ENCAISSÉS": away_points_encaisses
                    },
                },
                "LEAGUE": {
                    "ID DE LA LIGUE": league_id,
                    "NOM DE LA LIGUE": nom_league
                },
                "SAISON": saison,
            }
                }

        try:
            with open(chemin_fichier_json, "w", encoding="utf-8") as f:
                json.dump(metadata, f, ensure_ascii=False, indent=4)
            print(f"Equipe '{team_name}' (PAYS {country}) (ID {team_id}) sauvegardée dans '{chemin_fichier_json}'")
        except OSError as e:
            print(f"Erreur lors de la sauvegarde de l'équipe '{team_id}' : {e}")




