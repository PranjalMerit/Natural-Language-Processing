import os
import json
import re
import spacy
import unicodedata
from bs4 import BeautifulSoup
from textblob import TextBlob
from textblob import Word
from spacy.lang.en.stop_words import STOP_WORDS as stopwords
nlp = spacy.load('en_core_web_sm')
from googletrans import Translator
from textblob.sentiments import NaiveBayesAnalyzer

# Ensure the filename matches the actual file on disk: 'Contraction.json'
fpath = os.path.join(os.path.dirname(__file__), 'data', 'Contraction.json')

def load_contractions():
    with open(fpath, 'r') as f:
        return json.load(f)

contractions = load_contractions()

def word_count(x):
    """ Returns number of words in a text """
    return len(str(x).split())
def char_count(x):
    pattern = r'\s'
    return len(re.sub(pattern, '', x))
def avg_word_length(x):
    """ Returns average word length in a text """
    return char_count(x)/word_count(x)
def stopword_count(x):
    """ Returns number of stopwords in a text """
    temp = len([word for word in str(x).lower().split() if word in stopwords])
    return temp
def hashtag_count(x):
    """ Returns number of hashtags in a text """
    return len(re.findall(r'#\w+', str(x)))
def mention_count(x):
    """ Returns number of mentions in a text """
    return len(re.findall(r'@\w+', str(x)))
def numeric_count(x):
    """ Returns number of numeric terms in a text """
    return len(re.findall(r'\b\d+\b', str(x)))
def uppercase_count(x):
    """ Returns number of uppercase words in a text """
    return len([word for word in str(x).split() if word.isupper()]) 


### B. Preprocessing and Cleaning
def to_lower_case(x):
    """ Converts all characters to lowercase """
    return str(x).lower()
def contraction_to_expansion(x):
    """ Expands contractions in a text """
    return ' '.join([contractions.get(word.lower(), word) for word in x.split()])
def remove_emails(x):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[A-Z|a-z]{2,}\b'
    return re.sub(pattern, '', x)        
def count_emails(x):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+[A-Z|a-z]{2,}\b'
    return len(re.findall(pattern, str(x)))
def count_urls(x):
    pattern = r'http\S+|www\S+|https\S+'
    return len(re.findall(pattern, x))
def remove_urls(x):
    pattern = r'http\S+|www\S+|https\S+'
    return re.sub(pattern, '', x)
def count_retweets(x):
    pattern = r'\bRT @\w+'
    return len(re.findall(pattern, str(x)))
def remove_retweets(x):
    pattern = r'\bRT @\w+'
    return re.sub(pattern, '', x)   
def remove_html_tags(x):
    """ Removes HTML tags from a text """
    return BeautifulSoup(x, "lxml").get_text()
def remove_accented_chars(x):
    """ Removes accented characters from a text """
    return unicodedata.normalize('NFKD', x).e
def remove_mentions(x):
    pattern = r'@\w+'
    return re.sub(pattern, '', x).strip()
def remove_special_chars(x):
    """ Removes special characters from a text """
    pattern = r'[^\w\s]'
    return re.sub(pattern, '', x)
def remove_repeated_chars(x):
    """ Removes repeated characters from a text """
    pattern = r'(.)\1+'
    return re.sub(pattern, r'\1\1', x)
def remove_stop_words(x):
    return ' '.join([word for word in x.split() if word not in stopwords])
def lemmatize_noun_verb(x):
    """ Lemmatizes a text """
    doc = nlp(x)
    tokens = []
    for token in doc:
        if token.pos_ in ['NOUN', 'VERB']:
            tokens.append(token.lemma_)
        else:
            tokens.append(token.text)
    x = ' '.join(tokens)
    pattern = r'\s\.'
    x = re.sub(pattern, '.', x)
    return x      
def lemmatize(x):
      doc = nlp(x)
      return ' '.join([token.lemma_ for token in doc])
def remove_common_words(x,common_words):
    return ' '.join([word for word in x.split() if word not in common_words])
    """ Removes most common n words from a text """
def remove_rare_words(x, rare_words):    
    return ' '.join([word for word in x.split() if word not in rare_words])

def correct_spelling(x):
    """ Corrects spelling mistakes in a text """
    words = []
    for word in x.split():
        w = Word(word)
        words.append(w.correct())
    return ' '.join(words)
def get_noun_phrase(x):
    """ Extracts noun phrases from a text """
    blob = TextBlob(x)
    noun_phrase = blob.noun_phrases
    return noun_phrase
def n_grams(x, n=2):
    return list(TextBlob(x).ngrams(n))
def singularize_word(x):
    """ Converts plural word to singular form """
    blob = TextBlob(x)
    return ' '.join([word.singularize() if tag in ['NNS'] else word for word, tag in blob.tags])
def pluralize_word(x):
    """ Converts singular word to plural form """
    blob = TextBlob(x)
    return ' '.join([word.pluralize() if tag in ['NN'] else word for word, tag in blob.tags])
def sentiment_analysis(x):
    """ Returns sentiment polarity and subjectivity """
    return TextBlob(x, analyzer = NaiveBayesAnalyzer()).sentiment.classification
def detect_language(x):
    """ Detects language of a text """
    translator = Translator()
    return translator.detect(x).lang
def translate(x,dest = 'en'):
    translator = Translator()
    return translator.translate(x, dest=dest).text
