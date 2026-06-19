import time
from stt_module import ecouter
from nlp_module import charger_intents, detecter_intention
import nlp_module
from response_generator import generer_reponse
from tts_module import parler

def main():
    intents = charger_intents("C:/Users/X1/documents/assistant_vocal_nlp/intents.json")

    parler("Assistant vocal activé. Je vous écoute.")

    while True:
        debut = time.time()

        texte = ecouter()
        if not texte:
            continue

        intention = detecter_intention(texte, intents)
        print(f"🎯 Intention détectée : {intention}")

        reponse = generer_reponse(intention, texte, nlp_module)
        parler(reponse)

        duree = time.time() - debut
        print(f"⏱️ Temps total : {duree:.2f}s")

        if intention == "au_revoir":
            break

if __name__ == "__main__":
    main()