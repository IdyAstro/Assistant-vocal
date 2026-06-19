import spacy 

nlp = spacy.load("fr_core_news_sm")

doc = nlp("Qu'est ce que la photosynthèse ?")

for token in doc:
    print(token.text, token.lemma_, token.pos_, token.dep_)