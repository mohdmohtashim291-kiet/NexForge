from keybert import KeyBERT


model = KeyBERT()


def generate_tags(text):

    keywords = model.extract_keywords(
        text,
        keyphrase_ngram_range=(1,2),
        stop_words="english",
        top_n=5
    )

    tags = []

    for word, score in keywords:
        tags.append(word)

    return tags