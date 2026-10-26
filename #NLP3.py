#NLP3
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import spacy
from pypdf import PdfReader

nlp = spacy.load("en_core_web_md")

from pathlib import Path
from pypdf import PdfReader

folder = Path(r"C:\Users\Jasmeet Singh\OneDrive\Desktop\Real_estate_articles")
pdf_paths = sorted(folder.glob("*.pdf"))  # PDFs directly inside this folder

articles = []
article_names = []

for pdf_path in pdf_paths:
    reader = PdfReader(pdf_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)

    if text.strip():
        articles.append(text)
        article_names.append(pdf_path.name)

from bs4 import BeautifulSoup

def clean_text(text):

    text = BeautifulSoup(text, "html.parser").get_text()
   # text = re.sub(r"Chilla / Manauli.*?Page \d+", " ", text)   # running header
    text = re.sub(r"[\u2013\u2014\-_]", " ", text)             # hyphen, en/em dash, slash
    text = re.sub(r"[’']s\b", "", text)                         # possessives
#    text = text.replace("•", ". ")
    text = re.sub(r"(?<=[a-z,])\n(?=[a-z])", " ", text)         # rejoin wrapped lines
    return re.sub(r"[ \t]+", " ", text)

processed_articles = [clean_text(article) for article in articles]  # Keep capitalization


# These are phrases already extracted from the target article by KeyBERT



#entities = list(dict.fromkeys(
   # f"{ent.text}: {ent.label_}"
    #for ent in doc.ents
#))

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS
from keybert import KeyBERT

kw_model = KeyBERT()
negations = {"not", "no", "nor"}
custom_stop_words = sorted(set(ENGLISH_STOP_WORDS) - negations)

keywords = kw_model.extract_keywords(
    processed_articles,  # Assuming you want to extract keywords from the first article
    keyphrase_ngram_range=(2, 4),
    use_mmr=True,
    diversity=0.4,
    top_n=40,
    stop_words=custom_stop_words,
)

keyphrases = [phrase for phrase, score in keywords]

def lemmatize(text):

    doc = nlp(text)
    return " ".join(
        token.text.lower() if token.like_num or token.lower_ in {"not", "no", "nor"}
        else token.lemma_.lower()
        for token in doc
        if not token.is_punct and not token.is_space
    )

#articles = [lemmatize(article) for article in articles]
#keyphrases = [lemmatize(phrase) for phrase in keyphrases]


vectorizer = TfidfVectorizer(
    ngram_range=(1, 1),                 # Scores words through three-word phrases
    token_pattern=r"(?u)\b\w+\b",        # Includes numeric tokens
    stop_words=custom_stop_words,                     # Avoid accidentally removing "not"
)

tfidf_matrix = vectorizer.fit_transform(articles)
terms = vectorizer.get_feature_names_out()
target_scores = dict(zip(
    terms,
    tfidf_matrix.getrow(target_index).toarray().ravel()
))
for i, article_text in enumerate(articles):
    target_scores = dict(zip(
        terms,
        tfidf_matrix.getrow(i).toarray().ravel()
    ))

top_keywords = {
    word for word, score in sorted ( target_scores.items(), key= lambda item: item[1], reverse=True)if score >0  
}

ranked_phrases = []
for phrase, keybert_score in keywords:
    phrase_words = set(vectorizer.build_analyzer()((phrase)))
    matched_words = phrase_words & top_keywords

    if matched_words:
        tfidf_rank_score = sum(
            target_scores[word] for word in phrase_words
            if word in target_scores
        ) / len(phrase_words)

        ranked_phrases.append(
            (phrase, tfidf_rank_score, keybert_score)
        )

ranked_phrases.sort(
    key=lambda item: (item[1], item[2]),
    reverse=True
)

# Print ranked phrases, without showing the numeric scores
#print([phrase for phrase, _, _ in ranked_phrases])
for phrase, tfidf_score, keybert_score in ranked_phrases:
    print(f'{phrase}' )