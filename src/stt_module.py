import speech_recognition as sr

def ecouter():
    """Capture l'audio du micro et le transcrit en texte (français)."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Je vous écoute...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        texte = r.recognize_google(audio, language="fr-FR")
        print(f"🗣️ Vous avez dit : {texte}")
        return texte
    except sr.UnknownValueError:
        print("❌ Je n'ai pas compris l'audio.")
        return ""
    except sr.RequestError as e:
        print(f"❌ Erreur de service STT : {e}")
        return ""