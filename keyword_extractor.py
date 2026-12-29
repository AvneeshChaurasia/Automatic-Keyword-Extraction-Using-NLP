import yake

def extract_keywords(text, max_keywords=10, max_ngram_size=3):
    """
    Extract important keywords and phrases from input text
    using the YAKE keyword extraction algorithm.
    """

    if not isinstance(text, str) or not text.strip():
        return []

    extractor = yake.KeywordExtractor(
        lan="en",
        n=max_ngram_size,
        dedupLim=0.9,
        top=max_keywords
    )

    keywords = extractor.extract_keywords(text)

    # YAKE returns (keyword, score) pairs.
    # Lower scores indicate more relevant keywords.
    results = [
        {"keyword": keyword, "score": round(float(score), 5)}
        for keyword, score in keywords
    ]

    return results