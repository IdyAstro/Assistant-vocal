import json
import unicodedata
import os

def normaliser(texte):
    """Supprime les accents et met en minuscule pour faciliter le matching."""
    texte = texte.lower()
    texte = unicodedata.normalize('NFD', texte)
    texte = ''.join(c for c in texte if unicodedata.category(c) != 'Mn')
    return texte

def charger_intents(chemin="intent.json"):
    """Charge le fichier d'intents en acceptant soit 'intent.json' soit 'intents.json'.

    Si `chemin` est fourni, on le tente d'abord, puis on essaie l'autre variante.
    """
    chemins_a_tester = [chemin]
    # proposer l'autre variante si l'utilisateur a une version au singulier/pluriel
    base = os.path.basename(chemin)
    if base == "intent.json":
        chemins_a_tester.append("intents.json")
    elif base == "intents.json":
        chemins_a_tester.append("intent.json")
    else:
        chemins_a_tester.extend(["intent.json", "intents.json"])

    for ch in chemins_a_tester:
        try:
            with open(ch, "r", encoding="utf-8") as f:
                return json.load(f)
        except FileNotFoundError:
            continue

    raise FileNotFoundError(
        f"Aucun fichier d'intents trouvé. Tentés: {', '.join(chemins_a_tester)}. CWD={os.getcwd()}"
    )

def detecter_intention(texte, intents):
    texte_norm = normaliser(texte)
    for intention, mots_cles in intents.items():
        for mot in mots_cles:
            if normaliser(mot) in texte_norm:
                return intention
    return "inconnu"

def extraire_sujet(texte, mots_declencheurs):
    """Extrait ce qui suit le mot-clé déclencheur (ex: 'définition de l'IA' -> 'l'IA')."""
    texte_norm = normaliser(texte)
    for mot in mots_declencheurs:
        mot_norm = normaliser(mot)
        if mot_norm in texte_norm:
            idx = texte_norm.find(mot_norm) + len(mot_norm)
            return texte[idx:].strip(" ?.!")
    return texte