from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def retrieve(query, chunks, top_k=3):
    documents = chunks + [query]

    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(documents)

    query_vector = vectors[-1]
    chunk_vectors = vectors[:-1]

    scores = cosine_similarity(query_vector, chunk_vectors).flatten()

    ranked = sorted(
        zip(scores, chunks),
        reverse=True,
        key=lambda x: x[0]
    )

    return ranked[:top_k]