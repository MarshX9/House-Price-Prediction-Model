#NLP
#extracting text from a PDF and collecting the text in full_text
from pypdf import PdfReader

reader = PdfReader(r"D:\Downloads\Chilla_Manauli_Sector81-82_Real_Estate_Blog.pdf")
print(len(reader.pages))
full_text = ''
for page in reader.pages:
    text = page.extract_text()
    if text:
        full_text += text + '\n'


#Text preprocessing
##removing special correctors 
import re
import string
from bs4 import BeautifulSoup

def clean_text(text):

    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r'http\S+|www\S+', '', text)
    text = re.sub(r'[-_/]', ' ', text)
    text = re.sub(r'[^\w\s]', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\W+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text
cleaned_text = (clean_text(full_text))
##print(cleaned_text)


import spacy


nlp = spacy.load("en_core_web_sm")
nlp.max_length = max(nlp.max_length, len(full_text) + 1)

def aspect_candidates(text):
    doc = nlp(text)
    candidates = set()

    for chunk in doc.noun_chunks:
        words = [
            token for token in chunk
            if not token.is_stop
            and (token.is_alpha or token.like_num)
            and token.pos_ not in {"DET", "ADP", "CCONJ"}
        ]

        # Keep phrases about things or concepts, not names alone.
        if words and any(token.pos_ == "NOUN" for token in words):
            if len(words) <= 5:
                candidates.add(" ".join(token.text.lower() for token in words))

    return sorted(candidates)

def lemmatize_text(text):
    doc = nlp(text)
    return " ".join(
        token.lemma_.lower() if not token.is_punct else token.text
        for token in doc
        if not token.is_space
    )

candidates = aspect_candidates(cleaned_text)


#dealing with redundant words by steming the keyword output, the keyord output will go into the following function which will return a stemmed version 
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def stem_key(phrase):
    return " ".join(stemmer.stem(w) for w in phrase.split())

# here is where we deal with duplication of the stemed keywords
def dedupe(keywords):
    seen = {}
    for phrase, score in keywords:      # KeyBERT returns these sorted by score
        key = stem_key(phrase)
        if key not in seen:
            seen[key] = (phrase, score)
    return list(seen.values())
lemmatized_text = lemmatize_text(cleaned_text.lower())
candidates = list(dict.fromkeys(lemmatize_text(phrase) for phrase in candidates))

from keybert import KeyBERT

kw_model = KeyBERT()
keywords = kw_model.extract_keywords( lemmatized_text, candidates=candidates,
    keyphrase_ngram_range=(1, 3),
    use_mmr=True,
    diversity=0.45,
    top_n=40,)
keywords= dedupe(keywords)
print(keywords)  



# Remove the stop words 

##print("Stopword Removed Corpus:\n", filtered_text)

# reducing words to their base form

#from nltk.stem import PorterStemmer

#stemmer = PorterStemmer()
#stemmed_text= [stemmer.stem(word) for word in filtered_text] 
##print(stemmed_text)

# Keyword extraction using KeyBERT
 #Installation

