#NLP_2
#work flow: we will use Spacy to extrract names of the entities and the candidates for keyword extraction
#for that wr would need to clean our data but we will not remove the punctutations or convert everything into lowercasr 

import spacy
from pypdf import PdfReader

nlp = spacy.load("en_core_web_md")

reader = PdfReader(r"D:\Downloads\Chilla_Manauli_Sector81-82_Real_Estate_Blog (1).pdf")
full_text = ''
for page in reader.pages:
    text = page.extract_text()
    if text:
       full_text += text + '\n'

#file_path = r"D:\Downloads\Indian_express_Chd_realestate.txt"
#with open(file_path, "r", encoding="utf-8-sig") as file:
 #   full_text = file.read()

#print(full_text[:500])  # Preview the first 500 characters
#import trafilatura

#html = trafilatura.fetch_url("https://indianexpress.com/article/cities/chandigarh/next-wave-property-boom-chandigarh-tricity-expected-lead-real-estate-growth-10885881/")
#full_text = trafilatura.extract(html,favor_recall=True include_comments=False, include_tables=False)

    
import re
import string
from bs4 import BeautifulSoup

def clean_text(text):

    text = BeautifulSoup(text, "html.parser").get_text()
    text = re.sub(r"Chilla / Manauli.*?Page \d+", " ", text)   # running header
    text = re.sub(r"[\u2013\u2014\-_]", " ", text)             # hyphen, en/em dash, slash
    text = re.sub(r"[’']s\b", "", text)                         # possessives
    text = text.replace("•", ". ")
    text = re.sub(r"(?<=[a-z,])\n(?=[a-z])", " ", text)         # rejoin wrapped lines
    return re.sub(r"[ \t]+", " ", text)

cleaned_text = clean_text(full_text)  # Keep capitalization
doc = nlp(cleaned_text)

entities = list(dict.fromkeys(
    f"{ent.text}: {ent.label_}"
    for ent in doc.ents
))

def aspect_candidates(doc):
    candidates = set()

    for chunk in doc.noun_chunks:
        # Skip phrases containing a proper noun or named-entity token
        if any(token.pos_ == "PROPN" or token.ent_type_ for token in chunk):
            continue

        words = [
            token for token in chunk
            if not token.is_stop
            and (token.is_alpha or token.like_num)
            and token.pos_ not in {"DET", "ADP", "CCONJ"}
        ]

        if words and any(token.pos_ == "NOUN" for token in words) and len(words) <= 5:
            candidates.add(" ".join(token.text.lower() for token in words))

    return sorted(candidates)

candidates = aspect_candidates(doc)


from keybert import KeyBERT
kw_model = KeyBERT()
keywords = kw_model.extract_keywords(
    cleaned_text,
    #candidates=candidates,
    keyphrase_ngram_range=(2, 4),
    use_mmr=True,
    diversity=0.4,
    top_n=40,
)

print("Keywords:", keywords)
#print("Entities:", entities)
#print(full_text)