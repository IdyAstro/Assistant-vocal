import pyttsx3

def parler(texte):
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)  # vitesse de parole
    # Optionnel : choisir une voix française si disponible
    for voix in engine.getProperty('voices'):
        if "fr" in voix.id.lower() or "french" in voix.name.lower():
            engine.setProperty('voice', voix.id)
            break
    print(f"🔊 Assistant : {texte}")
    engine.say(texte)
    engine.runAndWait()