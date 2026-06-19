import spacy 
nlp = spacy.load("fr_core_news_sm")

def preprocess_text(text):
    doc = nlp(text)
    keywords = []
    for token in doc:
        if not token.is_stop and not token.is_punct:
            keywords.append(token.lemma_)

        return keywords 