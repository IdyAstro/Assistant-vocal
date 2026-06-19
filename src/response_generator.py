import requests

def reponse_meteo(ville="Paris"):
    # Exemple avec une API gratuite (à remplacer par ta propre clé OpenWeatherMap)
    try:
        url = f"https://wttr.in/{ville}?format=%C+%t"
        r = requests.get(url, timeout=5)
        return f"À {ville}, il fait {r.text.strip()}."
    except Exception:
        return "Désolé, je n'arrive pas à récupérer la météo pour le moment."

def reponse_wikipedia(sujet):
    try:
        url = f"https://fr.wikipedia.org/api/rest_v1/page/summary/{sujet}"
        r = requests.get(url, timeout=5)
        data = r.json()
        if "extract" in data:
            return data["extract"][:400]  # on limite la longueur pour le TTS
        return f"Je n'ai pas trouvé d'information précise sur {sujet}."
    except Exception:
        return "Désolé, je n'ai pas pu récupérer cette information."

def generer_reponse(intention, texte_original, nlp_module):
    if intention == "salutation":
        return "Bonjour ! Comment puis-je vous aider ?"

    elif intention == "au_revoir":
        return "Au revoir, à bientôt !"

    elif intention == "meteo":
        return reponse_meteo("Paris")  # tu peux extraire la ville dynamiquement

    elif intention == "definition":
        sujet = nlp_module.extraire_sujet(texte_original, ["définition de", "c'est quoi", "qu'est-ce que"])
        return reponse_wikipedia(sujet)

    elif intention == "explication":
        sujet = nlp_module.extraire_sujet(texte_original, ["explique-moi", "comment fonctionne"])
        return reponse_wikipedia(sujet)

    else:
        return "Je n'ai pas bien compris votre demande, pouvez-vous reformuler ?"