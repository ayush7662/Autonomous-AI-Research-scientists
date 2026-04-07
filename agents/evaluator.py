def evaluate(answer):
    text = answer["text"]
    score = min(100, len(text) // 15)

    return {
        "score":score,
        "length":len(text)

    }