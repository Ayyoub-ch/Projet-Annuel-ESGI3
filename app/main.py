# Streamlit App

import streamlit as st
import requests
import json
import pandas as pd
import json
import datetime
import numpy as np

# ========================================
# Configuration
# ========================================
BASE_URL = "http://127.0.0.1:8080"

API_FOOTBALL = f"{BASE_URL}"

# ========================================
# VERIFICATION DE LA CONNECTION À L'API FOOTBALL
# ========================================
def check_api_connection(api_url):
    try:
        response = requests.get(api_url)
        response.raise_for_status()  # Vérifie si la requête a réussi (code 200)
        return True, response.json()  # Retourne True et les données JSON
    except requests.exceptions.RequestException as e:
        return False, str(e)  # Retourne False et le message d'erreur

# ========================================
# APPEL DE L'API FOOTBALL
# ========================================
def fetch_data(endpoint, params=None):
    url = f"{BASE_URL}{endpoint}"
    try:
        response = requests.get(url, params=params)
        
        if response.status_code == 404:
            return None  # On renvoie gentiment None, sans rien afficher à l'écran
        
        response.raise_for_status()  # Vérifie si la requête a réussi (code 200)
        return response.json()  # Retourne les données JSON
    
    except requests.exceptions.RequestException as e:
        st.error(f"Erreur lors de l'appel à l'API : {e}")
        return None
    
# ========================================
# NETTOYE LES DONNÉES POUR LES COLONNES "EQUIPES", "MEMBRES DE L'EQUIPE" ET "MATCHES"
# ========================================
def extract_name(val):
  # 1. Si la cellule est un dictionnaire (ex: {'ID': 12617, 'NOM': '1.0mb', ...})
  if isinstance(val, dict):
    return val.get("NOM", str(val))

  # 2. Si la cellule est une liste de dictionnaires
  elif isinstance(val, list):
    names = [
        item.get("NOM", str(item)) if isinstance(item, dict) else str(item)
        for item in val
    ]
    return ", ".join(names)

  # 3. Si c'est du texte simple (ex: "Pas d'informations sur l'équipe") ou vide/NaN
  return str(val)




# ========================================
# VARIABLES POUR API E-SPORT
# ========================================

FOOTBALL_TYPES = ["Choisir une catégorie", "Equipes", "Ligues", "Matchs" ]

moments_foot_match = ["Choisir un filtre", "Maintenant", "Par Période", "Par Année", "Par Ligue"]
moments_foot_ligue_team = ["Choisir un filtre", "Par Pays"]

ligues = ["Choisir une ligue", "Can", "Caf", "Copa America", "Euro", "Fifa", "France", "Premier League", "Uefa", "Coupe du Monde"]

pays_anglais = [
    'Choose a country',
    # A
    'Albania', 'Algeria', 'Andorra', 'Angola', 'Antigua-And-Barbuda', 'Argentina', 'Armenia', 'Aruba', 'Australia', 'Austria', 'Azerbaijan',
    # B
    'Bahrain', 'Bangladesh', 'Barbados', 'Belarus', 'Belgium', 'Belize', 'Benin', 'Bermuda', 'Bhutan', 'Bolivia', 'Bosnia', 'Botswana', 'Brazil', 'Bulgaria', 'Burkina-Faso', 'Burundi',
    # C
    'Cambodia', 'Cameroon', 'Canada', 'Chile', 'China', 'Chinese-Taipei', 'Colombia', 'Congo', 'Congo-DR', 'Costa-Rica', 'Crimea', 'Croatia', 'Cuba', 'Curacao', 'Cyprus', 'Czech-Republic',
    # D
    'Denmark', 'Dominican-Republic',
    # E
    'Ecuador', 'Egypt', 'El-Salvador', 'England', 'Estonia', 'Eswatini', 'Ethiopia',
    # F
    'Faroe-Islands', 'Fiji', 'Finland', 'France',
    # G
    'Gabon', 'Gambia', 'Georgia', 'Germany', 'Ghana', 'Gibraltar', 'Greece', 'Grenada', 'Guadeloupe', 'Guatemala', 'Guinea',
    # H
    'Haiti', 'Honduras', 'Hong-Kong', 'Hungary',
    # I
    'Iceland', 'India', 'Indonesia', 'Iran', 'Iraq', 'Ireland', 'Israel', 'Italy', 'Ivory-Coast',
    # J
    'Jamaica', 'Japan', 'Jordan',
    # K
    'Kazakhstan', 'Kenya', 'Kosovo', 'Kuwait', 'Kyrgyzstan',
    # L
    'Laos', 'Latvia', 'Lebanon', 'Lesotho', 'Liberia', 'Libya', 'Liechtenstein', 'Lithuania', 'Luxembourg',
    # M
    'Macau', 'Macedonia', 'Malawi', 'Malaysia', 'Maldives', 'Mali', 'Malta', 'Mauritania', 'Mauritius', 'Mexico', 'Moldova', 'Mongolia', 'Montenegro', 'Morocco', 'Myanmar',
    # N
    'Namibia', 'Nepal', 'Netherlands', 'New-Zealand', 'Nicaragua', 'Nigeria', 'Northern-Ireland', 'Norway',
    # O
    'Oman',
    # P
    'Pakistan', 'Palestine', 'Panama', 'Paraguay', 'Peru', 'Philippines', 'Poland', 'Portugal',
    # Q
    'Qatar',
    # R
    'Romania', 'Russia', 'Rwanda',
    # S
    'San-Marino', 'Saudi-Arabia', 'Scotland', 'Senegal', 'Serbia', 'Singapore', 'Slovakia', 'Slovenia', 'Somalia', 'South-Africa', 'South-Korea', 'Spain', 'Sudan', 'Suriname', 'Sweden', 'Switzerland', 'Syria',
    # T
    'Tajikistan', 'Tanzania', 'Thailand', 'Togo', 'Trinidad-And-Tobago', 'Tunisia', 'Turkey', 'Turkmenistan',
    # U
    'Uganda', 'Ukraine', 'United-Arab-Emirates', 'Uruguay', 'USA', 'Uzbekistan',
    # V
    'Venezuela', 'Vietnam',
    # W
    'Wales', 'World',
    # Y
    'Yemen',
    # Z
    'Zambia', 'Zimbabwe',
]

pays_francais = [
    'Choisir un pays',
    # A
    'Afrique du Sud', 'Albanie', 'Algérie', 'Allemagne', 'Andorre', 'Angleterre', 'Angola', 'Antigua-et-Barbuda', 'Arabie saoudite', 'Argentine', 'Arménie', 'Aruba', 'Australie', 'Autriche', 'Azerbaïdjan',
    # B
    'Bahreïn', 'Bangladesh', 'Barbade', 'Belgique', 'Belize', 'Bermudes', 'Bénin', 'Bhoutan', 'Biélorussie', 'Birmanie', 'Bolivie', 'Bosnie-Herzégovine', 'Botswana', 'Brésil', 'Bulgarie', 'Burkina Faso', 'Burundi',
    # C
    'Cambodge', 'Cameroun', 'Canada', 'Chili', 'Chine', 'Chypre', 'Colombie', 'Congo', 'Corée du Sud', 'Costa Rica', 'Côte d’Ivoire', 'Crimée', 'Croatie', 'Cuba', 'Curaçao',
    # D
    'Danemark',
    # E
    'Espagne', 'Estonie', 'Eswatini', 'Écosse', 'Égypte', 'Émirats arabes unis', 'Équateur', 'États-Unis', 'Éthiopie',
    # F
    'Fidji', 'Finlande', 'France',
    # G
    'Gabon', 'Gambie', 'Géorgie', 'Ghana', 'Gibraltar', 'Grenade', 'Grèce', 'Guadeloupe', 'Guatemala', 'Guinée',
    # H
    'Haïti', 'Honduras', 'Hong Kong', 'Hongrie',
    # I
    'Inde', 'Indonésie', 'Irak', 'Iran', 'Irlande', 'Irlande du Nord', 'Islande', 'Israël', 'Italie', 'Îles Féroé',
    # J
    'Jamaïque', 'Japon', 'Jordanie',
    # K
    'Kazakhstan', 'Kenya', 'Kirghizistan', 'Kosovo', 'Koweït',
    # L
    'Laos', 'Lesotho', 'Lettonie', 'Liban', 'Libéria', 'Libye', 'Liechtenstein', 'Lituanie', 'Luxembourg',
    # M
    'Macao', 'Macédoine du Nord', 'Malaisie', 'Malawi', 'Maldives', 'Mali', 'Malte', 'Maroc', 'Maurice', 'Mauritanie', 'Mexique', 'Moldavie', 'Monde', 'Mongolie', 'Monténégro',
    # N
    'Namibie', 'Népal', 'Nicaragua', 'Nigeria', 'Norvège', 'Nouvelle-Zélande',
    # O
    'Oman', 'Ouganda', 'Ouzbékistan',
    # P
    'Pakistan', 'Palestine', 'Panama', 'Paraguay', 'Pays de Galles', 'Pays-Bas', 'Pérou', 'Philippines', 'Pologne', 'Portugal',
    # Q
    'Qatar',
    # R
    'République démocratique du Congo', 'République dominicaine', 'République tchèque', 'Roumanie', 'Russie', 'Rwanda',
    # S
    'Saint-Marin', 'Salvador', 'Serbie', 'Sénégal', 'Singapour', 'Slovaquie', 'Slovénie', 'Somalie', 'Soudan', 'Suède', 'Suisse', 'Suriname', 'Syrie',
    # T
    'Tadjikistan', 'Taïwan chinois', 'Tanzanie', 'Thaïlande', 'Togo', 'Trinité-et-Tobago', 'Tunisie', 'Turkménistan', 'Turquie',
    # U
    'Ukraine', 'Uruguay',
    # V
    'Venezuela', 'Viêt Nam',
    # Y
    'Yémen',
    # Z
    'Zambie', 'Zimbabwe',
]

st.title("SportSphere")

# ========================================
# Sidebar - Navigation
# ========================================

st.sidebar.title("Navigation")

# Vérification de la connexion de l'API
is_connected_foot, api_response_foot = check_api_connection(BASE_URL)

if is_connected_foot:
    st.sidebar.success("API Football Connectée")
else:
    st.sidebar.error("API Football Non disponible")
    
st.sidebar.markdown("---")

router_choice = st.sidebar.radio(
    "Choisir un service :",
    ["Accueil", "Football"]
)

# On nettoie les données si on change de page
# clear_data_on_page_change(router_choice)


# ========================================
# Pages
# ========================================

if router_choice =="Accueil":
    st.header("Bienvenue sur l'interface SportSphere pour les données E-Sports")
    
    st.markdown("""
    Cette interface permet d'intéragir avec les APIs Open Data pour récupérer des données en lien
    avec le Sport. Cette version de l'interface se concentrera sur l'E-Sport
    
    ### Services disponibles
    
    | Service | Description |
    | ------- | ----------- |
    | **Football** | Récupère les données de football |
    
    ### Statut des APIs 
    """)
    
    if is_connected_foot:
        st.success("L'API Football est en ligne et opérationnelle.")
        st.json(api_response_foot)
    else:
        st.error("L'API Football n'est pas accessible. Vérifiez qu'elle est bien lancée sur " + API_FOOTBALL)

elif router_choice == "Football":
    
    category = st.selectbox("Catégorie :", FOOTBALL_TYPES)
    
    
    # =============
    # EQUIPES
    # =============
    
    if category == "Equipes" :
        st.header("Equipes")
        st.markdown("Récupère les données des équipes de chaque pays. ")
        
        cat = "team"
        
        # Variables par défaut
        endpoint = None
        params = None
        filename = None
        
        moments = st.selectbox("Moment :", moments_foot_ligue_team)
        
        if moments == "Par Pays":
            
            pays = st.selectbox("Pays :", pays_francais)
            
            if pays == "Afrique du Sud":
                pays = "South Africa"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Albanie":
                pays = "Albania"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                               
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
            
            
            
            if pays == "Uruguay":
                pays = "Uruguay"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données", key="zambie_button_1"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json",key="zambie_download_1"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Venezuela":
                pays = "Venezuela"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données", key="zambie_button_2"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json",key="zambie_download_2"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Viêt Nam":
                pays = "Vietnam"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données", key="zambie_button_3"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json",key="zambie_download_3"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Yémen":
                pays = "Yemen"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données", key="zambie_button_4"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json",key="zambie_download_4"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Zambie":
                pays = "Zambia"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données", key="zambie_button_5"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json",key="zambie_download_5"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if pays == "Zimbabwe":
                pays = "Zimbabwe"
                endpoint = f"/{cat}/{pays}/pays"
                filename = f"teams_{pays}_now.json"
                
                if st.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                            
                    if api_response is None:
                        st.warning(f"Aucun ligue en cours trouvé pour {pays}.")
                        st.stop()
                    else:
                        df = pd.json_normalize(fetch_data(endpoint))
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df.empty:
                            st.warning(f"Aucune donnée disponible pour {pays} à ce moment.")
                            st.stop()
                            
                        
                        df = df.rename(
                            columns = {
                                "DONNEES GENERALES DE L'EQUIPE'.ID": "ID Equipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NOM": "Nom de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.CODE": "Code de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.PAYS": "Pays de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.ANNEE FONDATION": "Année de Fondation de l'équipe",
                                "DONNEES GENERALES DE L'EQUIPE'.NATIONALE": "Equipe Nationale",
                                
                                "STADE.ID": "ID Stade",
                                "STADE.NOM": "Nom du Stade",
                                "STADE.ADRESSE": "Adresse du Stade",
                                "STADE.VILLE": "Ville du Stade",
                                "STADE.CAPACITE": "Capacité du Stade",
                                "STADE.SURFACE": "Surface du Stade",
                                
                            }
                        )
                        st.write(f"Données récupérées pour {pays} avec succès !")
                        st.dataframe(df)
                        st.write("Données des tournois :")
                        # st.dataframe(tournois_details)
                        
                    
                    st.write("Données brutes :")
                    st.json(fetch_data(endpoint))
                    if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
    
    
    # # =============
    # # Ligues
    # # =============
    # if category == "Ligues" :
    #     st.header("Ligues")
    #     st.markdown("Récupère les données des ligues E-Sport. ")
        
    #     cat = "league"
        
    #     # Variables par défaut
    #     endpoint = None
    #     params = None
    #     filename = None
        
    #     moments = st.selectbox("Moment :", moments_foot_ligue_team)
        
    #     if moments == "Maintenant":
            
    #         ligue = st.selectbox("Ligue :", ligues)
            
    #         if ligue == "Call of Duty":
    #             endpoint = f"/{cat}/{ligue}/now"
    #             filename = f"ligues_{ligue}_now.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {ligue}.")
    #                     st.stop()
    #                 else:
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de Call of Duty pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                         }
    #                     )
    #                     st.write(f"Données récupérées pour {ligue} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(api_response)
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")

            
    #         elif ligue == "Counter Strike":
    #             endpoint = f"/{cat}/{ligue}/now"
    #             filename = f"ligues_{ligue}_now.json"

    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                                                                    
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {ligue}.")
    #                     st.stop()
    #                 else:
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de Counter Strike pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                         "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                         "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                         "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                         "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                         "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                         "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                         "SERIE.ID": "ID Série",
    #                         "SERIE.NOM": "Nom de la Série",
    #                         "SERIE.ANNEE": "Année de la Série",
    #                         "SERIE.SAISON": "Saison de la Série",
    #                         "SERIE.DATE DE DEBUT": "Date de début",
    #                         "SERIE.HEURE DE DEBUT": "Heure de début",
    #                         "SERIE.DATE DE FIN": "Date de fin",
    #                         "SERIE.HEURE DE FIN": "Heure de fin"
    #                         }
    #                     )
    #                     st.write("Données récupérées pour Counter Strike avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(api_response)
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                

    #         elif ligue == "Dota 2":
    #             endpoint = f"/{cat}/{ligue}/now"
    #             filename = f"ligues_{ligue}_now.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                    
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {ligue}.")
    #                     st.stop()
    #                 else:
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de Dota 2 pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Dota 2 avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #         elif videogame == "King of Glory":
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                                        
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de King of Glory pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour King of Glory avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #         elif videogame == "League of Legends":
    #             videogame = "LoL"
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                                        
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de League of Legends pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour League of Legends avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")

            
    #         elif videogame == "Mobile Legends : Bang Bang":
    #             videogame = "Mobile Legends Bang Bang"
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de Mobile Legends : Bang Bang pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Mobile Legends : Bang Bang avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")

    #         elif videogame == "Overwatch":
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint)
                    
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else :
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
                        
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues d'Overwatch pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Mobile Legends : Bang Bang avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")    
                    
                    
    #         elif videogame == "Rainbow 6 Siege":
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues de Rainbow 6 Siege pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Rainbow 6 Siege avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")

            
    #         elif videogame == "Starcraft 2":
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,)):
    #                 api_response = fetch_data(endpoint)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les ligues Starcraft 2 pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Starcraft 2 avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")

                
    #         elif videogame == "Valorant":
    #             endpoint = f"/{cat}/{videogame}/now"
    #             filename = f"ligues_{videogame}_now.json"
                
    #             if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,)):
    #                 api_response = fetch_data(endpoint)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue en cours trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour pour les ligues de {videogame} pour le moment.")
    #                         st.stop()
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write("Données récupérées pour Valorant avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")


        
    #     if moments == "Par Période":
            
    #         videogame = st.selectbox("Jeu Vidéo :", jeux)
            
    #         if videogame == "Call of Duty":
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue existante trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #         elif videogame == "Counter Strike":
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                 api_response = fetch_data(endpoint,params)
                                                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                    
    #         elif videogame == "Dota 2":
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                    
                
    #         elif videogame == "King of Glory":
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "League of Legends":
    #             videogame = "LoL"
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "Mobile Legends : Bang Bang":
    #             videogame = "Mobile Legends Bang Bang"
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "Overwatch":
    #             date1 = st.date_input("Date de début :", value=datetime.date.today())
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                    
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else :
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(api_response)
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(api_response)
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
                
    #         elif videogame == "Rainbow 6 Siege":
    #             date1 = st.date_input("Date de début :", value=datetime.date(2026, 1, 1))
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "Starcraft 2":
    #             date1 = st.date_input("Date de début :", value=datetime.date(2026, 1, 1))
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                    
                
    #         elif videogame == "Valorant":
    #             date1 = st.date_input("Date de début :", value=datetime.date(2026, 1, 1))
    #             date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #             params = {
    #                 "date1": date1,
    #                 "date2": date2
    #             }
    #             endpoint = f"/{cat}/{videogame}/period"
    #             filename = f"ligues_{videogame}_period.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucune ligue trouvée pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     date2_str = date2.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}&date2={date2_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #     if moments == "Par Date":
            
    #         videogame = st.selectbox("Jeu Vidéo :", jeux)
            
    #         if videogame == "Call of Duty":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
                    
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
    #         elif videogame == "Counter Strike":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                                                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
    #         elif videogame == "Dota 2":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
                        
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
    #         elif videogame == "King of Glory":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                                                
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
                        
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "League of Legends":
    #             videogame = "LoL"
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                    
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour League of Legends pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                         }
    #                     )
    #                     st.write(f"Données récupérées pour League of Legends avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "Mobile Legends : Bang Bang":
    #             videogame = "Mobile Legends Bang Bang"
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                                        
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour Mobile Legends : Bang Bang pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour Mobile Legends : Bang Bang avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
            
            
    #         elif videogame == "Overwatch":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
                    
    #                 api_response = fetch_data(endpoint,params)
                    
                    
    #                 if api_response is None:
    #                     st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else :
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(api_response)
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
    #         elif videogame == "Rainbow 6 Siege":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                        
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
    #         elif videogame == "Starcraft 2":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                        
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
    #         elif videogame == "Valorant":
    #             date1 = st.date_input("Date :", value=datetime.date.today())
    #             params = {
    #                 "date1": date1
    #             }
    #             endpoint = f"/{cat}/{videogame}/date"
    #             filename = f"ligues_{videogame}_date.json"
                
    #             if st.button("Récupérer les données"):
    #                 api_response = fetch_data(endpoint,params)
                                                            
    #                 if api_response is None:
    #                     st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                     st.stop()
    #                 else:
    #                     date1_str = date1.strftime("%Y-%m-%d")
    #                     params = f"date1={date1_str}"
    #                     df = pd.json_normalize(fetch_data(endpoint, params=params))
                        
    #                     if df.empty:
    #                         st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                         st.stop()
                            
    #                     df = df.rename(
    #                         columns = {
    #                             "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la Ligue",
    #                             "DONNEES GENERALES DE LA LIGUE.JEU VIDEO": "Jeu Vidéo",
    #                             "DONNEES GENERALES DE LA LIGUE.VERSION ACTUELLE DU JEU": "Version Actuelle",
    #                             "DONNEES GENERALES DE LA LIGUE.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                             "DONNEES GENERALES DE LA LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
                                
    #                             "SERIE.ID": "ID Série",
    #                             "SERIE.NOM": "Nom de la Série",
    #                             "SERIE.ANNEE": "Année de la Série",
    #                             "SERIE.SAISON": "Saison de la Série",
    #                             "SERIE.DATE DE DEBUT": "Date de début",
    #                             "SERIE.HEURE DE DEBUT": "Heure de début",
    #                             "SERIE.DATE DE FIN": "Date de fin",
    #                             "SERIE.HEURE DE FIN": "Heure de fin"
    #                                                 }
    #                     )
    #                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                     st.dataframe(df)
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint, params=params))
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint, params=params), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
                
    
    #             if moments == "Par Période":
                    
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                    
    #                 if videogame == "Call of Duty":     
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #                 if videogame == "Counter Strike":     
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                            
    #                 if videogame == "Dota 2":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")     
                    
    #                 if videogame == "King of Glory":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun tournoi trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :                    
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             date2_str = date2.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}&date2={date2_str}"
    #                             df = pd.json_normalize(fetch_data(endpoint, params=params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                                 st.stop()
    #                             else:
                                                                
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des matchs :")
    #                             st.dataframe(matchs_details)
    #                             st.write("Données des équipes :")
    #                             st.dataframe(equipes_details)
    #                             st.write("Données des membres des équipes :")
    #                             st.dataframe(membres_equipes_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")  
                            
                                   
    #                 if videogame == "League of Legends":
    #                     videogame = "Lol"
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun tournoi trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                            
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             date2_str = date2.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}&date2={date2_str}"
    #                             df = pd.json_normalize(fetch_data(endpoint, params=params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                                 st.stop()
    #                             else:
                                                                
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )
    #                             st.write("Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des matchs :")
    #                             st.dataframe(matchs_details)
    #                             st.write("Données des équipes :")
    #                             st.dataframe(equipes_details)
    #                             st.write("Données des membres des équipes :")
    #                             st.dataframe(membres_equipes_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")  
                            
    #                 if videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends Bang Bang"
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                
    #                         if api_response is None:
    #                             st.warning(f"Aucune série trouvée pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             date2_str = date2.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}&date2={date2_str}"
    #                             df = pd.json_normalize(fetch_data(endpoint, params=params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                                 st.stop()
    #                             else:
                                                                
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )
    #                             st.write("Données récupérées pour Mobile Legends : Bang Bang avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des matchs :")
    #                             st.dataframe(matchs_details)
    #                             st.write("Données des équipes :")
    #                             st.dataframe(equipes_details)
    #                             st.write("Données des membres des équipes :")
    #                             st.dataframe(membres_equipes_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")          
                                
                            
                    
    #                 if videogame == "Overwatch":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun tournoi trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                            
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             date2_str = date2.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}&date2={date2_str}"
    #                             df = pd.json_normalize(api_response)
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                                 st.stop()
    #                             else:
                                                                
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des matchs :")
    #                             st.dataframe(matchs_details)
    #                             st.write("Données des équipes :")
    #                             st.dataframe(equipes_details)
    #                             st.write("Données des membres des équipes :")
    #                             st.dataframe(membres_equipes_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                    
                    
                           
    #                 if videogame == "Rainbow 6 Siege":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                            
                            
    #                 if videogame == "Starcraft 2":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")  
                    
    #                 if videogame == "Valorant":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"tournois_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         date2_str = date2.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}&date2={date2_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2} pour {videogame}.")
    #                             st.stop()
    #                         else:
                                                            
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des matchs :")
    #                         st.dataframe(matchs_details)
    #                         st.write("Données des équipes :")
    #                         st.dataframe(equipes_details)
    #                         st.write("Données des membres des équipes :")
    #                         st.dataframe(membres_equipes_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint, params))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")  
                            
    #             if moments == "Par Date":
                            
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                    
    #                 if videogame == "Call of Duty":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             # Suppression de la colonne Tournois pour l'affichage
    #                             df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                
                                
    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                             df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                             df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                
    #                             # transition
    #                             equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                             membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                             equipes_details = pd.json_normalize(equipes_propres)
    #                             membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )
    #                             # st.write(df.columns.tolist())

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des matchs :")
    #                             st.dataframe(matchs_details)
    #                             st.write("Données des équipes :")
    #                             st.dataframe(equipes_details)
    #                             st.write("Données des membres des équipes :")
    #                             st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                
    #                 elif videogame == "Counter Strike":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                
    #                 elif videogame == "Dota 2":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
    #                 elif videogame == "King of Glory":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
                            
    #                         api_response = fetch_data(endpoint, params=params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                            
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
    #                             df = pd.json_normalize(api_response)
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                                 st.stop()
    #                             else:
    #                                 colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                                 # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression de la colonne Tournois pour l'affichage
    #                                     df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                        
                                        
    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                     df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                     df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                        
    #                                     # transition
    #                                     equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                     membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                        
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                     equipes_details = pd.json_normalize(equipes_propres)
    #                                     membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                        
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )

    #                                 st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                 st.dataframe(df_l)
    #                                 if "MATCHES" in df.columns:
    #                                     st.write("Données des matchs :")
    #                                     st.dataframe(matchs_details)
    #                                 if "EQUIPES" in df.columns:
    #                                     st.write("Données des équipes :")
    #                                     st.dataframe(equipes_details)
    #                                 if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                     st.write("Données des membres des équipes :")
    #                                     st.dataframe(membres_equipes_details)
                                    
                                    
    #                                 st.write("Données brutes :")
    #                                 st.json(fetch_data(endpoint, params))
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    #                 elif videogame == "League of Legends":
    #                     videogame = "LoL"
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
                            
    #                         api_response = fetch_data(endpoint, params=params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun tournois trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                            
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
    #                             df = pd.json_normalize(fetch_data(endpoint, params=params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                                 st.stop()
    #                             else:
    #                                 colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                                 # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression de la colonne Tournois pour l'affichage
    #                                     df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                        
                                        
    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                     df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                     df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                        
    #                                     # transition
    #                                     equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                     membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                        
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                     equipes_details = pd.json_normalize(equipes_propres)
    #                                     membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                        
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )

    #                                 st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                 st.dataframe(df_l)
    #                                 if "MATCHES" in df.columns:
    #                                     st.write("Données des matchs :")
    #                                     st.dataframe(matchs_details)
    #                                 if "EQUIPES" in df.columns:
    #                                     st.write("Données des équipes :")
    #                                     st.dataframe(equipes_details)
    #                                 if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                     st.write("Données des membres des équipes :")
    #                                     st.dataframe(membres_equipes_details)
                                    
                                    
    #                                 st.write("Données brutes :")
    #                                 st.json(fetch_data(endpoint, params))
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
                        
    #                 elif videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends  Bang Bang"
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
                    
                    
    #                 elif videogame == "Overwatch":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
    #                             df = pd.json_normalize(fetch_data(endpoint, params=params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                                 st.stop()
    #                             else:
    #                                 colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                                 # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression de la colonne Tournois pour l'affichage
    #                                     df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                        
                                        
    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                     df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                     df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                        
    #                                     # transition
    #                                     equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                     membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                        
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                     equipes_details = pd.json_normalize(equipes_propres)
    #                                     membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                        
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                 columns={
    #                                     # Données générales du tournoi
    #                                     "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                     "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                     "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                     "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                     "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                     # Données de la ligue 
    #                                     "LIGUE.NOM": "Nom de la ligue",
    #                                     "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                     "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                     # Données de la série
    #                                     "SERIE.NOM": "Nom de la série",
    #                                     "SERIE.ANNEE": "Année de la série",
    #                                     "SERIE.SAISON": "Saison de la série",
    #                                     "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                     "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                     "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                                 }
    #                         )

    #                                 st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                 st.dataframe(df_l)
    #                                 if "MATCHES" in df.columns:
    #                                     st.write("Données des matchs :")
    #                                     st.dataframe(matchs_details)
    #                                 if "EQUIPES" in df.columns:
    #                                     st.write("Données des équipes :")
    #                                     st.dataframe(equipes_details)
    #                                 if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                     st.write("Données des membres des équipes :")
    #                                     st.dataframe(membres_equipes_details)
                                    
                                    
    #                                 st.write("Données brutes :")
    #                                 st.json(fetch_data(endpoint, params))
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
                    
                    
                    
    #                 elif videogame == "Rainbow 6 Siege":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                    
                    
                    
                    
                    
    #                 elif videogame == "Starcraft 2":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                        
    #                 elif videogame == "Valorant":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"tournois_{videogame}_date.json"
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,params)):
    #                         date1_str = date1.strftime("%Y-%m-%d")
    #                         params = f"date1={date1_str}"
    #                         df = pd.json_normalize(fetch_data(endpoint, params=params))
                            
    #                         if df.empty:
    #                             st.warning(f"Aucune donnée disponible pour {videogame} pour cette date.")
    #                             st.stop()
    #                         else:
    #                             colonnes_supplementaires = ["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"]
    #                             # On n'exécute le drop que si TOUTES les colonnes sont bien présentes
    #                             if all(col in df.columns for col in colonnes_supplementaires):
    #                                 # Suppression de la colonne Tournois pour l'affichage
    #                                 df_l = df.drop(columns=["MATCHES", "EQUIPES", "MEMBRES DE L'EQUIPE"])
                                    
                                    
    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_mt_exploded = df.explode("MATCHES").reset_index(drop=True)
    #                                 df_e = df.explode("EQUIPES").reset_index(drop=True)
    #                                 df_m = df.explode("MEMBRES DE L'EQUIPE").reset_index(drop=True)
                                    
    #                                 # transition
    #                                 equipes_propres = df_e["EQUIPES"][df_e["EQUIPES"].apply(lambda x: isinstance(x, dict))]
    #                                 membres_propres = df_m["MEMBRES DE L'EQUIPE"][df_m["MEMBRES DE L'EQUIPE"].apply(lambda x: isinstance(x, dict))]
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 matchs_details = pd.json_normalize(df_mt_exploded["MATCHES"])
    #                                 equipes_details = pd.json_normalize(equipes_propres)
    #                                 membres_equipes_details = pd.json_normalize(membres_propres, record_path=["JOUEURS"])
                                    
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                             columns={
    #                                 # Données générales du tournoi
    #                                 "DONNEES GENERALES DU TOURNOIS.ID": "ID Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.NOM": "Nom du Tournoi",
    #                                 "DONNEES GENERALES DU TOURNOIS.JEU VIDEO": "Jeu Vidéo",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE DEBUT": "Date de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE DEBUT": "Heure de début",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE FIN": "Date de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE FIN": "Heure de fin",
    #                                 "DONNEES GENERALES DU TOURNOIS.DATE DE LA DERNIERE MODIFICATION": "Dernière modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.HEURE DE LA DERNIERE MODIFICATION": "Heure modification",
    #                                 "DONNEES GENERALES DU TOURNOIS.ANNEE": "Année",
    #                                 "DONNEES GENERALES DU TOURNOIS.SAISON": "Saison",
    #                                 # Données de la ligue 
    #                                 "LIGUE.NOM": "Nom de la ligue",
    #                                 "LIGUE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la ligue",
    #                                 "LIGUE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la ligue",
    #                                 # Données de la série
    #                                 "SERIE.NOM": "Nom de la série",
    #                                 "SERIE.ANNEE": "Année de la série",
    #                                 "SERIE.SAISON": "Saison de la série",
    #                                 "SERIE.DATE DE LA DERNIERE MODIFICATION": "Date de modification de la série",
    #                                 "SERIE.HEURE DE LA DERNIERE MODIFICATION": "Heure de modification de la série",
    #                                 "SERIE.ID DU VAINQUEUR": "ID du vainqueur de la série",
    #                             }
    #                     )

    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             if "MATCHES" in df.columns:
    #                                 st.write("Données des matchs :")
    #                                 st.dataframe(matchs_details)
    #                             if "EQUIPES" in df.columns:
    #                                 st.write("Données des équipes :")
    #                                 st.dataframe(equipes_details)
    #                             if "MEMBRES DE L'EQUIPE" in df.columns:
    #                                 st.write("Données des membres des équipes :")
    #                                 st.dataframe(membres_equipes_details)
                                
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint, params))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")            
                                                   
    # if category == "Matchs" :
    #             st.header("Matchs")
    #             st.markdown("Récupère les données des matchs E-Sport. ")
                
    #             cat = "match"
                
    #             # Variables par défaut
    #             endpoint = None
    #             params = None
    #             filename = None
                
    #             moments = st.selectbox("Moment :", moments_esport_match)
                
    #             if moments == "Maintenant":
                    
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                    
    #                 if videogame == "Call of Duty":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,)):
    #                         df = pd.json_normalize(fetch_data(endpoint))
    #                         if df.empty:
    #                             st.warning("Aucune donnée disponible pour le moment.")
    #                             st.stop()
    #                         else:
    #                             # Suppression des autres parties pour un affiche plus aéré
    #                             df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                             # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                             df_p = df.explode("PARTIES").reset_index(drop=True)
    #                             df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                             df_r = df.explode("RESULTATS").reset_index(drop=True)
                                
    #                             # Applatissement des colonnes imbriquées pour l'affichage
    #                             parties_details = pd.json_normalize(df_p["PARTIES"])
    #                             adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                             resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                
    #                             # Renommage des colonnes pour une meilleure lisibilité
    #                             df_l = df_l.rename(
    #                                 columns={
    #                                     "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                     "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                     "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                     "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                     "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                     "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                     "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                     "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                     "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                     "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                     "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                     "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                     "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                        
    #                                     "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                     "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                        
    #                                     "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                        
    #                                     # Tournoi
    #                                     "TOURNOI.ID": "ID Tournoi",
    #                                     "TOURNOI.NOM": "Nom du Tournoi", 
    #                                     "TOURNOI.TYPE": "Type du Tournoi", 
    #                                     "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                     "TOURNOI.REGION": "Région du Tournoi", 
    #                                     "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                     "TOURNOI.TIER": "Tier du Tournoi", 
    #                                     "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                     "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                     "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                     "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                     "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                     "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                     "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                     "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                     "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                        
    #                                     # Ligue
    #                                     "LIGUE.ID": "ID Ligue",
    #                                     "LIGUE.NOM": "Nom de la Ligue",
    #                                     "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                     "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                        
    #                                     # Série
    #                                     "SERIE.ID": "ID Série",
    #                                     "SERIE.NOM": "Nom de la Série",
    #                                     "SERIE.ANNEE": "Année de la Série",
    #                                     "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                     "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                     "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                     "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                     "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                     "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                     "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                 }
    #                             )
                            
                            
    #                         st.write(f"Données récupérées pour {videogame} avec succès !")
    #                         st.dataframe(df_l)
    #                         st.write("Données des parties :")
    #                         st.dataframe(parties_details)
    #                         st.write("Données des adversaires :")
    #                         st.dataframe(adversaires_details)
    #                         st.write("Données des résultats des matchs :")
    #                         st.dataframe(resultats_details)
                            
    #                         st.write("Données brutes :")
    #                         st.json(fetch_data(endpoint))
                            
    #                     if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                         st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                
                            
                            
    #                 if videogame == "Counter Strike":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(fetch_data(endpoint))
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")

                            
                            
    #                 if videogame == "Dota 2":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(fetch_data(endpoint))
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                            
                            
    #                 if videogame == "King of Glory":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")        
                     
                     
    #                 if videogame == "League of Legends":
    #                     videogame = "LoL"
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(fetch_data(endpoint))
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")       
                            

    #                 if videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends  Bang Bang"
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun ligue en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(fetch_data(endpoint))
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(fetch_data(endpoint))
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                            

                    
    #                 if videogame == "Overwatch":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                    
                    
                    
    #                 if videogame == "Rainbow 6 Siege":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")        
                                
                                
                                
    #                 if videogame == "Starcraft 2":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.") 
                                
                                
    #                 if videogame == "Valorant":
    #                     endpoint = f"/{cat}/{videogame}/now"
    #                     filename = f"matchs_{videogame}_now.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match en cours trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.") 
        
        
                
    #             if moments == "Par Période":
                    
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                                        
    #                 if videogame == "Call of Duty":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.TIER": "Tier du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                
                            
                            
    #                 if videogame == "Counter Strike":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")

                            
                            
    #                 if videogame == "Dota 2":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                            
                            
    #                 if videogame == "King of Glory":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")        
                        
                        
    #                 if videogame == "League of Legends":
    #                     videogame = "LoL"
                        
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")       
                            

    #                 if videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends Bang Bang"
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                            

                    
    #                 if videogame == "Overwatch":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")   
                    
                    
                    
    #                 if videogame == "Rainbow 6 Siege":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")        
                                
                                
                                
    #                 if videogame == "Starcraft 2":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.") 
                                
                                
    #                 if videogame == "Valorant":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     date2 = st.date_input("Date de fin :", value=datetime.date(2026, 12, 31))
    #                     params = {
    #                         "date1": date1,
    #                         "date2": date2
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/period"
    #                     filename = f"matchs_{videogame}_period.json"
                        
    #                     if st.button("Récupérer les données"):
                            
    #                         api_response = fetch_data(endpoint,params)
                            
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour entre le {date1} et le {date2}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour {videogame} avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.") 
                    
                    
                    
                    
                    
    #             if moments == "Par Date":
                    
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                    
    #                 if videogame == "Call of Duty":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                   
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                    
                                
                            
    #                 if videogame == "Counter Strike":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                            
    #                 if videogame == "Dota 2":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                            
    #                 if videogame == "King of Glory":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                        
    #                 if videogame == "League of Legends":
    #                     videogame = "LoL"
                        
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")       
                            

    #                 if videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends Bang Bang"
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            

                    
    #                 if videogame == "Overwatch":
    #                     date1 = st.date_input("Date de début :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                    
                    
    #                 if videogame == "Rainbow 6 Siege":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                                
                                
    #                 if videogame == "Starcraft 2":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                                
    #                 if videogame == "Valorant":
    #                     date1 = st.date_input("Date :", value=datetime.date.today())
    #                     params = {
    #                         "date1": date1,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/date"
    #                     filename = f"matchs_{videogame}_date.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             date1_str = date1.strftime("%Y-%m-%d")
    #                             params = f"date1={date1_str}"
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le {date1}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                    
                    
                    
    #             if moments == "Par Temps":
    #                 videogame = st.selectbox("Jeu Vidéo :", jeux)
                                        
    #                 if videogame == "Call of Duty":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
    #                             df = pd.json_normalize(api_response)
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le temps {time}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                    
                                
                            
    #                 if videogame == "Counter Strike":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :

                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning(f"Aucune donnée disponible pour le temps {time}.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                            
    #                 if videogame == "Dota 2":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                            
    #                 if videogame == "King of Glory":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                               
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                        
    #                 if videogame == "League of Legends":
    #                     videogame = "LoL"
                        
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                                                                                    
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else:
    #                             df = pd.json_normalize(api_response)
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour le moment.")
    #                                 st.stop()
    #                             else:
    #                                 # Suppression des autres parties pour un affiche plus aéré
    #                                 df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                 # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                 df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                 df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                 df_r = df.explode("RESULTATS").reset_index(drop=True)
                                    
    #                                 # Applatissement des colonnes imbriquées pour l'affichage
    #                                 parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                 adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                                 resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                                    
    #                                 # Renommage des colonnes pour une meilleure lisibilité
    #                                 df_l = df_l.rename(
    #                                     columns={
    #                                         "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.name": "Version du Jeu" ,
    #                                         "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU.current": "Version Actuelle" ,
    #                                         "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                         "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                         "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                         "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                         "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                            
    #                                         "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                            
    #                                         # Tournoi
    #                                         "TOURNOI.ID": "ID Tournoi",
    #                                         "TOURNOI.NOM": "Nom du Tournoi", 
    #                                         "TOURNOI.TYPE": "Type du Tournoi", 
    #                                         "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                         "TOURNOI.REGION": "Région du Tournoi", 
    #                                         "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                         "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                         "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                         "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                         "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                         "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                         "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                         "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                         "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                         "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                            
    #                                         # Ligue
    #                                         "LIGUE.ID": "ID Ligue",
    #                                         "LIGUE.NOM": "Nom de la Ligue",
    #                                         "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                         "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                            
    #                                         # Série
    #                                         "SERIE.ID": "ID Série",
    #                                         "SERIE.NOM": "Nom de la Série",
    #                                         "SERIE.ANNEE": "Année de la Série",
    #                                         "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                         "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                         "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                         "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                         "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                         "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                         "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                     }
    #                                 )
                                
                                
    #                             st.write(f"Données récupérées pour League of Legends avec succès !")
    #                             st.dataframe(df_l)
    #                             st.write("Données des parties :")
    #                             st.dataframe(parties_details)
    #                             st.write("Données des adversaires :")
    #                             st.dataframe(adversaires_details)
    #                             st.write("Données des résultats des matchs :")
    #                             st.dataframe(resultats_details)
                                
    #                             st.write("Données brutes :")
    #                             st.json(api_response)
                                
    #                         if st.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
    #                             st.success(f"Les données ont été téléchargées sous le nom {filename}.")       
                            

    #                 if videogame == "Mobile Legends : Bang Bang":
    #                     videogame = "Mobile Legends Bang Bang"
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour ce moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            

                    
    #                 if videogame == "Overwatch":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour ce moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                    
                    
    #                 if videogame == "Rainbow 6 Siege":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                               
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour ce moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                                
                                
    #                 if videogame == "Starcraft 2":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                               
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour ce moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                                            
                                
    #                 if videogame == "Valorant":
    #                     selected_time = st.selectbox("Temps :", times)
    #                     time_by_label = {
    #                         "Passé": "past",
    #                         "En cours": "running",
    #                         "A venir": "upcoming",
    #                     }
    #                     time = time_by_label[selected_time]
    #                     params = {
    #                         "time": time,
    #                     }
    #                     endpoint = f"/{cat}/{videogame}/time"
    #                     filename = f"matchs_{videogame}_time.json"
                        
    #                     if st.button("Récupérer les données"):
    #                         api_response = fetch_data(endpoint,params)
                                                        
    #                         if api_response is None:
    #                             st.warning(f"Aucun match trouvé pour {videogame}.")
    #                             st.stop()
    #                         else :
                                
    #                             df = pd.json_normalize(fetch_data(endpoint,params))
                                
    #                             if df.empty:
    #                                 st.warning("Aucune donnée disponible pour ce moment.")
    #                                 st.stop()
    #                             else:
                                    
    #                                 colonnes_supplementaires = ["PARTIES", "ADVERSAIRES", "RESULTATS"]
    #                                 if all(col in df.columns for col in colonnes_supplementaires):
    #                                     # Suppression des autres parties pour un affiche plus aéré
    #                                     df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                                     # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                                     df_p = df.explode("PARTIES").reset_index(drop=True)
    #                                     df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                                     df_r = df.explode("RESULTATS").reset_index(drop=True)
                                        
    #                                     #transition
    #                                     adversaires_propres = df_a["ADVERSAIRES"][df_a["ADVERSAIRES"].apply(lambda x: isinstance(x, dict))]
    #                                     resultats_propres = df_r["RESULTATS"][df_r["RESULTATS"].apply(lambda x: isinstance(x, dict))]
                                                                            
    #                                     # Applatissement des colonnes imbriquées pour l'affichage
    #                                     parties_details = pd.json_normalize(df_p["PARTIES"])
    #                                     adversaires_details = pd.json_normalize(adversaires_propres)
    #                                     resultats_details = pd.json_normalize(resultats_propres)
                    
    #                                     # Renommage des colonnes pour une meilleure lisibilité
    #                                     df_l = df_l.rename(
    #                                         columns={
    #                                             "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                             "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                             "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                             "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                             "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                             "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                             "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                                
    #                                             "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                                
    #                                             # Tournoi
    #                                             "TOURNOI.ID": "ID Tournoi",
    #                                             "TOURNOI.NOM": "Nom du Tournoi", 
    #                                             "TOURNOI.TYPE": "Type du Tournoi", 
    #                                             "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                             "TOURNOI.REGION": "Région du Tournoi", 
    #                                             "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                             "TOURNOI.TIER": "Tier du Tournoi", 
    #                                             "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                             "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                             "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                             "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                             "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                             "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                             "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                             "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                             "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                                
    #                                             # Ligue
    #                                             "LIGUE.ID": "ID Ligue",
    #                                             "LIGUE.NOM": "Nom de la Ligue",
    #                                             "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                             "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                                
    #                                             # Série
    #                                             "SERIE.ID": "ID Série",
    #                                             "SERIE.NOM": "Nom de la Série",
    #                                             "SERIE.ANNEE": "Année de la Série",
    #                                             "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                             "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                             "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                             "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                             "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                             "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                             "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                                         }
    #                                     )
    #                                     st.write(f"Données récupérées pour {videogame} avec succès !")
    #                                     st.dataframe(df_l)  
    #                                     if "PARTIES" in df.columns:
    #                                         st.write("Données des parties :")
    #                                         st.dataframe(parties_details)
    #                                     if "ADVERSAIRES" in df.columns:
    #                                         st.write("Données des adversaires :")
    #                                         st.dataframe(adversaires_details)
    #                                     if "RESULTATS" in df.columns:
    #                                         st.write("Données des résultats des matchs :")
    #                                         st.dataframe(resultats_details) 
                                    
    #                                     st.write("Données brutes :")
    #                                     st.json(api_response)
                                    
    #                             if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint,params), indent=4),file_name=filename,mime="application/json"):
    #                                 st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                    
                    
    #             if moments == "Annulé":
                    
    #                 endpoint = f"/{cat}/cancel"
    #                 filename = f"matchs_cancel.json"
                    
    #                 if st.button("Récupérer les données", on_click=fetch_data, args=(endpoint,)):
    #                     df = pd.json_normalize(fetch_data(endpoint))
    #                     if df.empty:
    #                         st.warning("Aucune donnée disponible pour les matchs annulés.")
    #                         st.stop()
    #                     else:
    #                         # Suppression des autres parties pour un affiche plus aéré
    #                         df_l = df.drop(columns=["PARTIES", "ADVERSAIRES", "RESULTATS"])

    #                         # Séparation entre les dictionnaires et les listes de dictionnaires pour l'affichage des données tabulaires
    #                         df_p = df.explode("PARTIES").reset_index(drop=True)
    #                         df_a = df.explode("ADVERSAIRES").reset_index(drop=True)
    #                         df_r = df.explode("RESULTATS").reset_index(drop=True)
                            
    #                         # Applatissement des colonnes imbriquées pour l'affichage
    #                         parties_details = pd.json_normalize(df_p["PARTIES"])
    #                         adversaires_details = pd.json_normalize(df_a["ADVERSAIRES"])
    #                         resultats_details = pd.json_normalize(df_r["RESULTATS"])
                                                            
    #                         # Renommage des colonnes pour une meilleure lisibilité
    #                         df_l = df_l.rename(
    #                             columns={
    #                                 "DONNEES GENERALES DU MATCH.ID": "ID Match" ,
    #                                 "DONNEES GENERALES DU MATCH.NOM": "Nom du Match" ,
    #                                 "DONNEES GENERALES DU MATCH.JEU VIDEO": "Jeu Vidéo" ,
    #                                 "DONNEES GENERALES DU MATCH.VERSION ACTUELLE DU JEU": "Version du Jeu" ,
    #                                 "DONNEES GENERALES DU MATCH.STATUT": "Statut du Match" ,
    #                                 "DONNEES GENERALES DU MATCH.NOMBRE DE PARTIE": "Nombre de Parties" ,
    #                                 "DONNEES GENERALES DU MATCH.DATE DE DEBUT": "Date de Début" ,
    #                                 "DONNEES GENERALES DU MATCH.HEURE DE DEBUT": "Heure de Début" ,
    #                                 "DONNEES GENERALES DU MATCH.DATE DE FIN": "Date de Fin" ,
    #                                 "DONNEES GENERALES DU MATCH.HEURE DE FIN": "Heure de Fin" ,
    #                                 "DONNEES GENERALES DU MATCH.DATE DE MODIFICATION": "Date de Modification" ,
    #                                 "DONNEES GENERALES DU MATCH.HEURE DE MODIFICATION": "Heure de Modification" ,
    #                                 "DONNEES GENERALES DU MATCH.STATS DETAILLEES": "Stats Détaillées" ,
                                    
    #                                 "DONNEES GENERALES DU MATCH.LIVE.SUPPORT": "Live Supporté" ,
    #                                 "DONNEES GENERALES DU MATCH.LIVE.OUVERTURE": "Info Ouverture" ,
                                    
    #                                 "DONNEES GENERALES DU MATCH.AVANTAGE DURANT LA PARTIE": "Avantage lors de la partie" ,
                                    
    #                                 # Tournoi
    #                                 "TOURNOI.ID": "ID Tournoi",
    #                                 "TOURNOI.NOM": "Nom du Tournoi", 
    #                                 "TOURNOI.TYPE": "Type du Tournoi", 
    #                                 "TOURNOI.PAYS": "Pays du Tournoi", 
    #                                 "TOURNOI.REGION": "Région du Tournoi", 
    #                                 "TOURNOI.CASH PRIZE": "Cash Prize du Tournoi", 
    #                                 "TOURNOI.TIER": "Tier du Tournoi", 
    #                                 "TOURNOI.VAINQUEUR": "Vainqueur du Tournoi", 
    #                                 "TOURNOI.DATE DE DEBUT": "Date de Début du Tournoi" ,
    #                                 "TOURNOI.HEURE DE DEBUT": "Heure de Début du Tournoi" ,
    #                                 "TOURNOI.DATE DE FIN": "Date de Fin du Tournoi" ,
    #                                 "TOURNOI.HEURE DE FIN": "Heure de Fin du Tournoi" ,
    #                                 "TOURNOI.DATE DE MODIFICATION": "Date de Modification du Tournoi" ,
    #                                 "TOURNOI.HEURE DE MODIFICATION": "Heure de Modification du Tournoi" ,
    #                                 "TOURNOI.STATS DETAILLEES": "Stats Détaillées du Tournoi", 
    #                                 "TOURNOI.LIVE SUPPORT": "Live Supporté du Tournoi", 
                                    
    #                                 # Ligue
    #                                 "LIGUE.ID": "ID Ligue",
    #                                 "LIGUE.NOM": "Nom de la Ligue",
    #                                 "LIGUE.DATE DE MODIFICATION": "Date dernière modification Ligue",
    #                                 "LIGUE.HEURE DE MODIFICATION": "Heure dernière modification Ligue",
                                    
    #                                 # Série
    #                                 "SERIE.ID": "ID Série",
    #                                 "SERIE.NOM": "Nom de la Série",
    #                                 "SERIE.ANNEE": "Année de la Série",
    #                                 "SERIE.VAINQUEUR": "Vainqueur de la Série",
    #                                 "SERIE.DATE DE DEBUT": "Date de début de la Série",
    #                                 "SERIE.HEURE DE DEBUT": "Heure de début de la Série",
    #                                 "SERIE.DATE DE FIN": "Date de fin de la Série",
    #                                 "SERIE.HEURE DE FIN": "Heure de fin de la Série",
    #                                 "SERIE.DATE DE MODIFICATION": "Date de Modification de la Série",
    #                                 "SERIE.HEURE DE MODIFICATION": "Heure de Modification de la Série",

    #                             }
    #                         )
                        
                        
    #                     st.write(f"Données récupérées pour les matchs annumlés avec succès !")
    #                     st.dataframe(df_l)
    #                     st.write("Données des parties :")
    #                     st.dataframe(parties_details)
    #                     st.write("Données des adversaires :")
    #                     st.dataframe(adversaires_details)
    #                     st.write("Données des résultats des matchs :")
    #                     st.dataframe(resultats_details)
                        
    #                     st.write("Données brutes :")
    #                     st.json(fetch_data(endpoint))
                        
    #                 if st.download_button(label="Télécharger les données",data=json.dumps(fetch_data(endpoint), indent=4),file_name=filename,mime="application/json"):
    #                     st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                                