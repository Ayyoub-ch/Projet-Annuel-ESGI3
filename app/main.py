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

annees = ["Choisir une année", "2022", "2023", "2024"]

ligues = ["Choisir une ligue", "Can", "Caf", "Copa America", "Euro", "Fifa", "France", "Jeux Olympiques", "Premier League", "Uefa", "Coupe du Monde"]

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

pays_teams = {
    'Choisir un pays': 'Choose a country',
    'Afrique du Sud': 'South-Africa',
    'Albanie': 'Albania',
    'Algérie': 'Algeria',
    'Allemagne': 'Germany',
    'Andorre': 'Andorra',
    'Angleterre': 'England',
    'Angola': 'Angola',
    'Antigua-et-Barbuda': 'Antigua-and-Barbuda',
    'Arabie saoudite': 'Saudi-Arabia',
    'Argentine': 'Argentina',
    'Arménie': 'Armenia',
    'Aruba': 'Aruba',
    'Australie': 'Australia',
    'Autriche': 'Austria',
    'Azerbaïdjan': 'Azerbaijan',
    'Bahreïn': 'Bahrain',
    'Bangladesh': 'Bangladesh',
    'Barbade': 'Barbados',
    'Belgique': 'Belgium',
    'Belize': 'Belize',
    'Bermudes': 'Bermuda',
    'Bénin': 'Benin',
    'Bhoutan': 'Bhutan',
    'Biélorussie': 'Belarus',
    'Birmanie': 'Myanmar',
    'Bolivie': 'Bolivia',
    'Bosnie-Herzégovine': 'Bosnia',
    'Botswana': 'Botswana',
    'Brésil': 'Brazil',
    'Bulgarie': 'Bulgaria',
    'Burkina Faso': 'Burkina-Faso',
    'Burundi': 'Burundi',
    'Cambodge': 'Cambodia',
    'Cameroun': 'Cameroon',
    'Canada': 'Canada',
    'Chili': 'Chile',
    'Chine': 'China',
    'Chypre': 'Cyprus',
    'Colombie': 'Colombia',
    'Congo': 'Congo',
    'Corée du Sud': 'South-Korea',
    'Costa Rica': 'Costa-Rica',
    'Côte d’Ivoire': 'Ivory-Coast',
    'Crimée': 'Crimea',
    'Croatie': 'Croatia',
    'Cuba': 'Cuba',
    'Curaçao': 'Curacao',
    'Danemark': 'Denmark',
    'Espagne': 'Spain',
    'Estonie': 'Estonia',
    'Eswatini': 'Eswatini',
    'Écosse': 'Scotland',
    'Égypte': 'Egypt',
    'Émirats Arabes Unis': 'United-Arab-Emirates',
    'Équateur': 'Ecuador',
    'États-Unis': 'USA',
    'Éthiopie': 'Ethiopia',
    'Fidji': 'Fiji',
    'Finlande': 'Finland',
    'France': 'France',
    'Gabon': 'Gabon',
    'Gambie': 'Gambia',
    'Géorgie': 'Georgia',
    'Ghana': 'Ghana',
    'Gibraltar': 'Gibraltar',
    'Grenade': 'Grenada',
    'Grèce': 'Greece',
    'Guadeloupe': 'Guadeloupe',
    'Guatemala': 'Guatemala',
    'Guinée': 'Guinea',
    'Haïti': 'Haiti',
    'Honduras': 'Honduras',
    'Hong Kong': 'Hong-Kong',
    'Hongrie': 'Hungary',
    'Inde': 'India',
    'Indonésie': 'Indonesia',
    'Irak': 'Iraq',
    'Iran': 'Iran',
    'Irlande': 'Ireland',
    'Irlande du Nord': 'Northern-Ireland',
    'Islande': 'Iceland',
    'Israël': 'Israel',
    'Italie': 'Italy',
    'Îles Féroé': 'Faroe-Islands',
    'Jamaïque': 'Jamaica',
    'Japon': 'Japan',
    'Jordanie': 'Jordan',
    'Kazakhstan': 'Kazakhstan',
    'Kenya': 'Kenya',
    'Kirghizistan': 'Kyrgyzstan',
    'Kosovo': 'Kosovo',
    'Koweït': 'Kuwait',
    'Laos': 'Laos',
    'Lesotho': 'Lesotho',
    'Lettonie': 'Latvia',
    'Liban': 'Lebanon',
    'Libéria': 'Liberia',
    'Libye': 'Libya',
    'Liechtenstein': 'Liechtenstein',
    'Lituanie': 'Lithuania',
    'Luxembourg': 'Luxembourg',
    'Macao': 'Macau',
    'Macédoine du Nord': 'Macedonia',
    'Malaisie': 'Malaysia',
    'Malawi': 'Malawi',
    'Maldives': 'Maldives',
    'Mali': 'Mali',
    'Malte': 'Malta',
    'Maroc': 'Morocco',
    'Maurice': 'Mauritius',
    'Mauritanie': 'Mauritania',
    'Mexique': 'Mexico',
    'Moldavie': 'Moldova',
    'Monde': 'World',
    'Mongolie': 'Mongolia',
    'Monténégro': 'Montenegro',
    'Namibie': 'Namibia',
    'Népal': 'Nepal',
    'Nicaragua': 'Nicaragua',
    'Nigeria': 'Nigeria',
    'Norvège': 'Norway',
    'Nouvelle-Zélande': 'New-Zealand',
    'Oman': 'Oman',
    'Ouganda': 'Uganda',
    'Ouzbékistan': 'Uzbekistan',
    'Pakistan': 'Pakistan',
    'Palestine': 'Palestine',
    'Panama': 'Panama',
    'Paraguay': 'Paraguay',
    'Pays de Galles': 'Wales',
    'Pays-Bas': 'Netherlands',
    'Pérou': 'Peru',
    'Philippines': 'Philippines',
    'Pologne': 'Poland',
    'Portugal': 'Portugal',
    'Qatar': 'Qatar',
    'République démocratique du Congo': 'Congo-DR',
    'République dominicaine': 'Dominican-Republic',
    'République tchèque': 'Czech-Republic',
    'Roumanie': 'Romania',
    'Russie': 'Russia',
    'Rwanda': 'Rwanda',
    'Saint-Marin': 'San-Marino',
    'Salvador': 'El-Salvador',
    'Serbie': 'Serbia',
    'Sénégal': 'Senegal',
    'Singapour': 'Singapore',
    'Slovaquie': 'Slovakia',
    'Slovénie': 'Slovenia',
    'Somalie': 'Somalia',
    'Soudan': 'Sudan',
    'Suède': 'Sweden',
    'Suisse': 'Switzerland',
    'Suriname': 'Suriname',
    'Syrie': 'Syria',
    'Tadjikistan': 'Tajikistan',
    'Taïwan chinois': 'Chinese-Taipei',
    'Tanzanie': 'Tanzania',
    'Thaïlande': 'Thailand',
    'Togo': 'Togo',
    'Trinité-et-Tobago': 'Trinidad-And-Tobago',
    'Tunisie': 'Tunisia',
    'Turkménistan': 'Turkmenistan',
    'Turquie': 'Turkey',
    'Ukraine': 'Ukraine',
    'Uruguay': 'Uruguay',
    'Venezuela': 'Venezuela',
    'Viêt Nam': 'Vietnam',
    'Yémen': 'Yemen',
    'Zambie': 'Zambia',
    'Zimbabwe': 'Zimbabwe',
}

pays_leagues = {
    'Choisir un pays': 'Choose a country',
    'Afrique du Sud': 'South-Africa',
    'Albanie': 'Albania',
    'Algérie': 'Algeria',
    'Allemagne': 'Germany',
    'Andorre': 'Andorra',
    'Angleterre': 'England',
    'Angola': 'Angola',
    'Antigua-et-Barbuda': 'Antigua-And-Barbuda',
    'Arabie saoudite': 'Saudi-Arabia',
    'Argentine': 'Argentina',
    'Arménie': 'Armenia',
    'Aruba': 'Aruba',
    'Australie': 'Australia',
    'Autriche': 'Austria',
    'Azerbaïdjan': 'Azerbaijan',
    'Bahreïn': 'Bahrain',
    'Bangladesh': 'Bangladesh',
    'Barbade': 'Barbados',
    'Belgique': 'Belgium',
    'Belize': 'Belize',
    'Bermudes': 'Bermuda',
    'Bénin': 'Benin',
    'Bhoutan': 'Bhutan',
    'Biélorussie': 'Belarus',
    'Birmanie': 'Myanmar',
    'Bolivie': 'Bolivia',
    'Bosnie-Herzégovine': 'Bosnia',
    'Botswana': 'Botswana',
    'Brésil': 'Brazil',
    'Bulgarie': 'Bulgaria',
    'Burkina Faso': 'Burkina-Faso',
    'Burundi': 'Burundi',
    'Cambodge': 'Cambodia',
    'Cameroun': 'Cameroon',
    'Canada': 'Canada',
    'Chili': 'Chile',
    'Chine': 'China',
    'Chypre': 'Cyprus',
    'Colombie': 'Colombia',
    'Congo': 'Congo',
    'Corée du Sud': 'South-Korea',
    'Costa Rica': 'Costa-Rica',
    'Côte d’Ivoire': 'Ivory-Coast',
    'Crimée': 'Crimea',
    'Croatie': 'Croatia',
    'Cuba': 'Cuba',
    'Curaçao': 'Curacao',
    'Danemark': 'Denmark',
    'Espagne': 'Spain',
    'Estonie': 'Estonia',
    'Eswatini': 'Eswatini',
    'Écosse': 'Scotland',
    'Égypte': 'Egypt',
    'Émirats Arabes Unis': 'United-Arab-Emirates',
    'Équateur': 'Ecuador',
    'États-Unis': 'USA',
    'Éthiopie': 'Ethiopia',
    'Fidji': 'Fiji',
    'Finlande': 'Finland',
    'France': 'France',
    'Gabon': 'Gabon',
    'Gambie': 'Gambia',
    'Géorgie': 'Georgia',
    'Ghana': 'Ghana',
    'Gibraltar': 'Gibraltar',
    'Grenade': 'Grenada',
    'Grèce': 'Greece',
    'Guadeloupe': 'Guadeloupe',
    'Guatemala': 'Guatemala',
    'Guinée': 'Guinea',
    'Haïti': 'Haiti',
    'Honduras': 'Honduras',
    'Hong Kong': 'Hong-Kong',
    'Hongrie': 'Hungary',
    'Inde': 'India',
    'Indonésie': 'Indonesia',
    'Irak': 'Iraq',
    'Iran': 'Iran',
    'Irlande': 'Ireland',
    'Irlande du Nord': 'Northern-Ireland',
    'Islande': 'Iceland',
    'Israël': 'Israel',
    'Italie': 'Italy',
    'Îles Féroé': 'Faroe-Islands',
    'Jamaïque': 'Jamaica',
    'Japon': 'Japan',
    'Jordanie': 'Jordan',
    'Kazakhstan': 'Kazakhstan',
    'Kenya': 'Kenya',
    'Kirghizistan': 'Kyrgyzstan',
    'Kosovo': 'Kosovo',
    'Koweït': 'Kuwait',
    'Laos': 'Laos',
    'Lesotho': 'Lesotho',
    'Lettonie': 'Latvia',
    'Liban': 'Lebanon',
    'Libéria': 'Liberia',
    'Libye': 'Libya',
    'Liechtenstein': 'Liechtenstein',
    'Lituanie': 'Lithuania',
    'Luxembourg': 'Luxembourg',
    'Macao': 'Macau',
    'Macédoine du Nord': 'Macedonia',
    'Malaisie': 'Malaysia',
    'Malawi': 'Malawi',
    'Maldives': 'Maldives',
    'Mali': 'Mali',
    'Malte': 'Malta',
    'Maroc': 'Morocco',
    'Maurice': 'Mauritius',
    'Mauritanie': 'Mauritania',
    'Mexique': 'Mexico',
    'Moldavie': 'Moldova',
    'Monde': 'World',
    'Mongolie': 'Mongolia',
    'Monténégro': 'Montenegro',
    'Namibie': 'Namibia',
    'Népal': 'Nepal',
    'Nicaragua': 'Nicaragua',
    'Nigeria': 'Nigeria',
    'Norvège': 'Norway',
    'Nouvelle-Zélande': 'New-Zealand',
    'Oman': 'Oman',
    'Ouganda': 'Uganda',
    'Ouzbékistan': 'Uzbekistan',
    'Pakistan': 'Pakistan',
    'Palestine': 'Palestine',
    'Panama': 'Panama',
    'Paraguay': 'Paraguay',
    'Pays de Galles': 'Wales',
    'Pays-Bas': 'Netherlands',
    'Pérou': 'Peru',
    'Philippines': 'Philippines',
    'Pologne': 'Poland',
    'Portugal': 'Portugal',
    'Qatar': 'Qatar',
    'République démocratique du Congo': 'Congo-DR',
    'République dominicaine': 'Dominican-Republic',
    'République tchèque': 'Czech-Republic',
    'Roumanie': 'Romania',
    'Russie': 'Russia',
    'Rwanda': 'Rwanda',
    'Saint-Marin': 'San-Marino',
    'Salvador': 'El-Salvador',
    'Serbie': 'Serbia',
    'Sénégal': 'Senegal',
    'Singapour': 'Singapore',
    'Slovaquie': 'Slovakia',
    'Slovénie': 'Slovenia',
    'Somalie': 'Somalia',
    'Soudan': 'Sudan',
    'Suède': 'Sweden',
    'Suisse': 'Switzerland',
    'Suriname': 'Suriname',
    'Syrie': 'Syria',
    'Tadjikistan': 'Tajikistan',
    'Taïwan chinois': 'Chinese-Taipei',
    'Tanzanie': 'Tanzania',
    'Thaïlande': 'Thailand',
    'Togo': 'Togo',
    'Trinité-et-Tobago': 'Trinidad-And-Tobago',
    'Tunisie': 'Tunisia',
    'Turkménistan': 'Turkmenistan',
    'Turquie': 'Turkey',
    'Ukraine': 'Ukraine',
    'Uruguay': 'Uruguay',
    'Venezuela': 'Venezuela',
    'Viêt Nam': 'Vietnam',
    'Yémen': 'Yemen',
    'Zambie': 'Zambia',
    'Zimbabwe': 'Zimbabwe',
}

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
        st.markdown("Récupère les données des équipes de football de chaque pays. ")
        
        cat = "team"
        
        # Variables par défaut
        endpoint = None
        params = None
        filename = None
        
        moments = st.selectbox("Moment :", moments_foot_ligue_team)
        
        if moments == "Par Pays":
            pays_selectionne = st.selectbox("Pays :", pays_francais)
            
            for (pays_fr, pays_en) in pays_teams.items():
                
                if pays_selectionne == pays_fr:
                    pays_selectionne = pays_en
                    endpoint = f"/{cat}/{pays_selectionne}/pays"
                    filename = f"teams_{pays_selectionne}_now.json"
                    
                    col1, col2 = st.columns(2)
                    
                    if col1.button("Récupérer les données"):
                        api_response = fetch_data(endpoint)
                                                                
                        if api_response is None:
                            st.warning(f"Aucun ligue en cours trouvé pour {pays_selectionne}.")
                            st.stop()
                        else:
                            df = pd.json_normalize(fetch_data(endpoint))
                            
                            # On vérifie si le DataFrame est vide avant de continuer
                            if df.empty:
                                st.warning(f"Aucune donnée disponible pour {pays_selectionne} à ce moment.")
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
                            st.write(f"Données récupérées pour {pays_selectionne} avec succès !")
                            st.dataframe(df)
                            # st.dataframe(tournois_details)
                            
                        
                        st.write("Données brutes :")
                        st.json(fetch_data(endpoint))
                        if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                            st.success(f"Les données ont été téléchargées sous le nom {filename}.")
                
    
    # =============
    # Ligues
    # =============
    if category == "Ligues" :
        st.header("Ligues")
        st.markdown("Récupère les données des ligues de football de chaque pays. ")
        
        cat = "league"
        
        # Variables par défaut
        endpoint = None
        params = None
        filename = None
        
        moments = st.selectbox("Moment :", moments_foot_ligue_team)
       
        if moments == "Par Pays":
            pays_selectionne = st.selectbox("Pays :", pays_francais)
        
            for (pays_fr, pays_en) in pays_leagues.items():
                    
                    if pays_selectionne == pays_fr:
                        pays_selectionne = pays_en
                        endpoint = f"/{cat}/{pays_selectionne}/pays"
                        filename = f"leagues_{pays_selectionne}_now.json"
                        
                        col1, col2 = st.columns(2)
                        
                        if col1.button("Récupérer les données"):
                            api_response = fetch_data(endpoint)
                                                                    
                            if api_response is None:
                                st.warning(f"Aucun ligue en cours trouvé pour {pays_selectionne}.")
                                st.stop()
                            else:
                                df = pd.json_normalize(fetch_data(endpoint))
                                
                                # On vérifie si le DataFrame est vide avant de continuer
                                if df.empty:
                                    st.warning(f"Aucune donnée disponible pour {pays_selectionne} à ce moment.")
                                    st.stop()
                                    
                                df = df.drop(columns=["SAISONS"])
                                df = df.rename(
                                    columns = {
                                        "DONNEES GENERALES DE LA LIGUE.ID": "ID Ligue",
                                        "DONNEES GENERALES DE LA LIGUE.NOM": "Nom de la ligue",
                                        "DONNEES GENERALES DE LA LIGUE.TYPE": "Type de la ligue",
                                    }
                                )
                                st.write(f"Données récupérées pour {pays_selectionne} avec succès !")
                                st.dataframe(df)
                            
                            st.write("Données brutes :")
                            st.json(fetch_data(endpoint))
                            if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                                st.success(f"Les données ont été téléchargées sous le nom {filename}.")


    # =============
    # Matchs
    # =============
    if category == "Matchs" :
        st.header("Matchs")
        st.markdown("Récupère les données des matchs de football de chaque pays. ")
        
        cat = "match"
        
        # Variables par défaut
        endpoint = None
        params = None
        filename = None
        
        moments = st.selectbox("Moment :", moments_foot_match)
        
        if moments == "Maintenant":
            endpoint = f"/{cat}/now"
            filename = f"matches_now.json"
            
            col1, col2 = st.columns(2)
            
            if col1.button("Récupérer les données"):
                api_response = fetch_data(endpoint)
                                                                    
                if api_response is None:
                    st.warning(f"Aucun match en cours trouvé pour maintenant.")
                    st.stop()
                else:
                    matchs = [match for groupe in api_response for match in groupe]
                    df_brut = pd.DataFrame(matchs)

                    colonnes_details = [
                        "PERIODES", "STADE", "STATUT", "LIGUE",
                        "EQUIPES", "BUTS", "SCORES",
                    ]

                    df_match = pd.json_normalize(
                        df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                    )
                    
                    # On vérifie si le DataFrame est vide avant de continuer
                    if df_match.empty:
                        st.warning(f"Aucun match en direct trouvé.")
                        st.stop()
                       
                    period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                    stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                    statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                    ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                    
                    equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                    
                    buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                    scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                    df_mc = df_match.rename(
                        columns = {
                            "DONNEES GENERALES DU MATCH.ID": "ID Match",
                            "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                            "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                            "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                            "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                            "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                        }
                    )
                    period_details = pd.json_normalize(
                        df_brut["PERIODES"].tolist()
                    ).rename(columns={
                        "PREMIERE PERIODE": "Première période",
                        "DEUXIEME PERIODE": "Deuxième période",
                    })
                    
                    stade_details = pd.json_normalize(
                        df_brut["STADE"].tolist()
                    ).rename(columns={
                        "ID": "ID Stade",
                        "NOM": "Nom du Stade",
                        "VILLE": "Ville du Stade",
                    })
                    
                    statut_details = pd.json_normalize(
                        df_brut["STATUT"].tolist()
                    ).rename(columns={
                        "RESULTAT": "Résultat",
                        "TEMPS ECOULE": "Temps écoulé",
                        "EXTRA": "Extra",
                    })
                    
                    ligue_details = pd.json_normalize(
                        df_brut["LIGUE"].tolist()
                    ).rename(columns={
                        "ID": "ID Ligue",
                        "NOM": "Nom ",
                        "PAYS": "Pays ",
                        "SAISON": "Saison",
                        "TOUR": "Nom du tour ",
                        "CLASSEMENT EXISTANT": "Classement existant",
                    })
                    
                    equipes_locales = equipes_details[
                        ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                    ].rename(columns={
                        "LOCAUX.ID": "ID équipe",
                        "LOCAUX.NOM": "Équipe locale",
                        "LOCAUX.VAINQUEUR": "Vainqueur",
                    })

                    equipes_visiteuses = equipes_details[
                        ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                    ].rename(columns={
                        "VISITEURS.ID": "ID équipe",
                        "VISITEURS.NOM": "Équipe visiteuse",
                        "VISITEURS.VAINQUEUR": "Vainqueur",
                    })
                    
                    
                    buts_details = pd.json_normalize(
                        df_brut["BUTS"].tolist()
                    ).rename(columns={
                        "LOCAUX": "Buts locaux",
                        "VISITEURS": "Buts visiteurs",
                    })
                    
                    scores_mitemps = scores_details[
                        ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                    ].rename(columns={
                        "MI-TEMPS.LOCAUX": "Scores locaux",
                        "MI-TEMPS.VISITEURS": "Scores visiteurs",
                    })
                    
                    scores_fulltime = scores_details[
                        ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                    ].rename(columns={
                        "TEMPS PLEIN.LOCAUX": "Scores locaux",
                        "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                    })
                    
                    scores_extra = scores_details[
                        ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                    ].rename(columns={
                        "EXTRA.LOCAUX": "Scores locaux",
                        "EXTRA.VISITEURS": "Scores visiteurs",
                    })
                    
                    scores_penalty = scores_details[
                        ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                    ].rename(columns={
                        "PENALTY.LOCAUX": "Scores locaux",
                        "PENALTY.VISITEURS": "Scores visiteurs",
                    })

                    st.write("Données des matchs récupérées avec succès !")
                    st.dataframe(df_mc)
                    
                    st.write("Données des périodes :")
                    st.dataframe(period_details)
                    
                    st.write("Données des stades :")
                    st.dataframe(stade_details)
                    
                    st.write("Données des statuts :")
                    st.dataframe(statut_details)
                    
                    st.write("Données des ligues :")
                    st.dataframe(ligue_details)
                    
                    st.write("Données des équipes :")
                    
                    st.write("Équipes locales :")
                    st.dataframe(equipes_locales)
                    
                    st.write("Équipes visiteuses :")
                    st.dataframe(equipes_visiteuses)
                    
                    st.write("Données des buts :")
                    st.dataframe(buts_details)
                    
                    st.write("Données des scores :")
                    
                    st.write("Données des scores à la mi-temps :")
                    st.dataframe(scores_mitemps)
                    
                    st.write("Données des scores en temps régulier :")
                    st.dataframe(scores_fulltime)
                    
                    st.write("Données des scores supplémentaires :")
                    st.dataframe(scores_extra)
                    
                    st.write("Données des scores aux pénalités :")
                    st.dataframe(scores_penalty)

                st.write("Données brutes :")
                st.json(api_response)
                if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                    st.success(f"Les données ont été téléchargées sous le nom {filename}.")


        if moments == "Par Ligue":
                            
            league_selectionne = st.selectbox("Ligue :", ligues)
            
            if league_selectionne == "Can":
            
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()

                        equipes_details = pd.json_normalize(
                            df_brut["EQUIPES"].tolist(),
                            sep=".",
                        )
                        scores_details = pd.json_normalize(
                            df_brut["SCORES"].tolist(),
                            sep=".",
                        )

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Caf":
            
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Copa America":
            
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Euro":
            
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Fifa":
                        
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "France":
                        

                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Jeux Olympiques":
                        
                league_selectionne = "Olympic Games"
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None or len(api_response) == 0:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Premier League":
                        
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Uefa":
                        
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match en cours trouvé pour maintenant.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match en direct trouvé.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if league_selectionne == "Coupe du Monde":
            
                league_selectionne = "World"
                endpoint = f"/{cat}/{league_selectionne}/league"
                filename = f"matches_{league_selectionne}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
        
        
        if moments == "Par Année":
                    
            league_selectionne = st.selectbox("Ligue :", ligues)
            
            if league_selectionne == "Can":
            
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year,
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()

                        equipes_details = pd.json_normalize(
                            df_brut["EQUIPES"].tolist(),
                            sep=".",
                        )
                        scores_details = pd.json_normalize(
                            df_brut["SCORES"].tolist(),
                            sep=".",
                        )

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Caf":
            
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year,
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Copa America":
            
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Euro":
            
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Fifa":
                        
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "France":
                        
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Jeux Olympiques":
                        
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                league_selectionne = "Olympic Games"
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None or len(api_response) == 0:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Premier League":
                        
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Uefa":
                        
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match en cours trouvé pour maintenant.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match en direct trouvé.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if league_selectionne == "Coupe du Monde":
            
                year = st.selectbox("Annee de début :", annees)
                params = {
                    "year": year
                }
                league_selectionne = "World"
                endpoint = f"/{cat}/{league_selectionne}/year"
                filename = f"matches_{league_selectionne}_{year}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
        
        
        
        if moments == "Par Période":
            
            league_selectionne = st.selectbox("Ligue :", ligues)
            
            if league_selectionne == "Can":
            
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()

                        equipes_details = pd.json_normalize(
                            df_brut["EQUIPES"].tolist(),
                            sep=".",
                        )
                        scores_details = pd.json_normalize(
                            df_brut["SCORES"].tolist(),
                            sep=".",
                        )

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Caf":
            
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Copa America":
            
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Euro":
            
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Fifa":
                        
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "France":
                        
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Jeux Olympiques":
                        
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                league_selectionne = "Olympic Games"
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None or len(api_response) == 0:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Premier League":
                        
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            
            if league_selectionne == "Uefa":
                        
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match en cours trouvé pour maintenant.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match en direct trouvé.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")
            
            if league_selectionne == "Coupe du Monde":
            
                year1 = st.selectbox("Annee de début :", annees)
                year2 = st.selectbox("Annee de fin :", annees)
                params = {
                    "year1": year1,
                    "year2": year2
                }
                league_selectionne = "World"
                endpoint = f"/{cat}/{league_selectionne}/period"
                filename = f"matches_{league_selectionne}_{year1}_{year2}.json"

                col1, col2 = st.columns(2)
                            
                if col1.button("Récupérer les données"):
                    api_response = fetch_data(endpoint,params)
                                                                        
                    if api_response is None:
                        st.warning(f"Aucun match trouvé pour cette période.")
                        st.stop()
                    else:
                        df_brut = pd.DataFrame(api_response)

                        colonnes_details = [
                            "PERIODES", "STADE", "STATUT", "LIGUE",
                            "EQUIPES", "BUTS", "SCORES",
                        ]

                        df_match = pd.json_normalize(
                            df_brut.drop(columns=colonnes_details).to_dict(orient="records")
                        )
                        
                        # On vérifie si le DataFrame est vide avant de continuer
                        if df_match.empty:
                            st.warning(f"Aucun match trouvé pour cette période.")
                            st.stop()
                            
                        period_details = pd.json_normalize(df_brut["PERIODES"].tolist())
                        stade_details = pd.json_normalize(df_brut["STADE"].tolist())
                        statut_details = pd.json_normalize(df_brut["STATUT"].tolist())
                        ligue_details = pd.json_normalize(df_brut["LIGUE"].tolist())
                        
                        equipes_details = pd.json_normalize(df_brut["EQUIPES"].tolist(),sep=".")
                        
                        buts_details = pd.json_normalize(df_brut["BUTS"].tolist())
                        scores_details = pd.json_normalize(df_brut["SCORES"].tolist(),sep=".")

                        df_mc = df_match.rename(
                            columns = {
                                "DONNEES GENERALES DU MATCH.ID": "ID Match",
                                "DONNEES GENERALES DU MATCH.ARBITRE": "Nom de l'arbitre",
                                "DONNEES GENERALES DU MATCH.ZONE": "Zone du match",
                                "DONNEES GENERALES DU MATCH.DATE": "Date du match",
                                "DONNEES GENERALES DU MATCH.HEURE": "Heure du match",
                                "DONNEES GENERALES DU MATCH.HORODATAGE": "Horodatage du match",
                            }
                        )
                        period_details = pd.json_normalize(
                            df_brut["PERIODES"].tolist()
                        ).rename(columns={
                            "PREMIERE PERIODE": "Première période",
                            "DEUXIEME PERIODE": "Deuxième période",
                        })
                        
                        stade_details = pd.json_normalize(
                            df_brut["STADE"].tolist()
                        ).rename(columns={
                            "ID": "ID Stade",
                            "NOM": "Nom du Stade",
                            "VILLE": "Ville du Stade",
                        })
                        
                        statut_details = pd.json_normalize(
                            df_brut["STATUT"].tolist()
                        ).rename(columns={
                            "RESULTAT": "Résultat",
                            "TEMPS ECOULE": "Temps écoulé",
                            "EXTRA": "Extra",
                        })
                        
                        ligue_details = pd.json_normalize(
                            df_brut["LIGUE"].tolist()
                        ).rename(columns={
                            "ID": "ID Ligue",
                            "NOM": "Nom ",
                            "PAYS": "Pays ",
                            "SAISON": "Saison",
                            "TOUR": "Nom du tour ",
                            "CLASSEMENT EXISTANT": "Classement existant",
                        })
                        
                        equipes_locales = equipes_details[
                            ["LOCAUX.ID", "LOCAUX.NOM", "LOCAUX.VAINQUEUR"]
                        ].rename(columns={
                            "LOCAUX.ID": "ID équipe",
                            "LOCAUX.NOM": "Équipe locale",
                            "LOCAUX.VAINQUEUR": "Vainqueur",
                        })

                        equipes_visiteuses = equipes_details[
                            ["VISITEURS.ID", "VISITEURS.NOM", "VISITEURS.VAINQUEUR"]
                        ].rename(columns={
                            "VISITEURS.ID": "ID équipe",
                            "VISITEURS.NOM": "Équipe visiteuse",
                            "VISITEURS.VAINQUEUR": "Vainqueur",
                        })
                        
                        
                        buts_details = pd.json_normalize(
                            df_brut["BUTS"].tolist()
                        ).rename(columns={
                            "LOCAUX": "Buts locaux",
                            "VISITEURS": "Buts visiteurs",
                        })
                        
                        scores_mitemps = scores_details[
                            ["MI-TEMPS.LOCAUX", "MI-TEMPS.VISITEURS"]
                        ].rename(columns={
                            "MI-TEMPS.LOCAUX": "Scores locaux",
                            "MI-TEMPS.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_fulltime = scores_details[
                            ["TEMPS PLEIN.LOCAUX", "TEMPS PLEIN.VISITEURS"]
                        ].rename(columns={
                            "TEMPS PLEIN.LOCAUX": "Scores locaux",
                            "TEMPS PLEIN.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_extra = scores_details[
                            ["EXTRA.LOCAUX", "EXTRA.VISITEURS"]
                        ].rename(columns={
                            "EXTRA.LOCAUX": "Scores locaux",
                            "EXTRA.VISITEURS": "Scores visiteurs",
                        })
                        
                        scores_penalty = scores_details[
                            ["PENALTY.LOCAUX", "PENALTY.VISITEURS"]
                        ].rename(columns={
                            "PENALTY.LOCAUX": "Scores locaux",
                            "PENALTY.VISITEURS": "Scores visiteurs",
                        })

                        st.write("Données des matchs récupérées avec succès !")
                        st.dataframe(df_mc)
                        
                        st.write("Données des périodes :")
                        st.dataframe(period_details)
                        
                        st.write("Données des stades :")
                        st.dataframe(stade_details)
                        
                        st.write("Données des statuts :")
                        st.dataframe(statut_details)
                        
                        st.write("Données des ligues :")
                        st.dataframe(ligue_details)
                        
                        st.write("Données des équipes :")
                        
                        st.write("Équipes locales :")
                        st.dataframe(equipes_locales)
                        
                        st.write("Équipes visiteuses :")
                        st.dataframe(equipes_visiteuses)
                        
                        st.write("Données des buts :")
                        st.dataframe(buts_details)
                        
                        st.write("Données des scores :")
                        
                        st.write("Données des scores à la mi-temps :")
                        st.dataframe(scores_mitemps)
                        
                        st.write("Données des scores en temps régulier :")
                        st.dataframe(scores_fulltime)
                        
                        st.write("Données des scores supplémentaires :")
                        st.dataframe(scores_extra)
                        
                        st.write("Données des scores aux pénalités :")
                        st.dataframe(scores_penalty)

                    st.write("Données brutes :")
                    st.json(api_response)
                    if col2.download_button(label="Télécharger les données",data=json.dumps(api_response, indent=4),file_name=filename,mime="application/json"):
                        st.success(f"Les données ont été téléchargées sous le nom {filename}.")