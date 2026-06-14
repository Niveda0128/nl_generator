import random

def classify_topic(topic):
    topic = topic.lower()

    fun_keywords = ["cricket", "movie", "music", "game", "food", "dance", "sports"]
    formal_keywords = ["ai", "quantum", "science", "technology", "economics", "healthcare", "data"]

    for word in fun_keywords:
        if word in topic:
            return "friendly"

    for word in formal_keywords:
        if word in topic:
            return "formal"

    return "neutral"


def decide_length(topic):
    topic = topic.lower()

    long_keywords = ["ai", "quantum", "healthcare", "technology", "science", "data"]

    if len(topic.split()) > 4:
        return "long"

    for word in long_keywords:
        if word in topic:
            return "long"

    if len(topic.split()) <= 2:
        return "short"

    return "medium"


def get_intro(topic, tone):
    topic = topic.lower()

    if tone == "friendly":
        return f"Hey! Let's explore {topic} in a fun and simple way 😊"

    elif tone == "formal":
        return f"{topic.title()} is an important topic with real-world applications."

    else:
        return f"{topic.title()} is an interesting topic to understand."


def generate_paragraph(topic, tone, length):
    intro = get_intro(topic, tone)

    extra_sentences = [
        f"{topic.title()} is widely discussed in modern applications.",
        f"It has many practical uses in real life.",
        f"Researchers are actively working on {topic}.",
        f"It continues to evolve with new advancements."
    ]

    if length == "short":
        return intro

    elif length == "medium":
        return intro + " " + random.choice(extra_sentences)

    else:
        return intro + " " + " ".join(extra_sentences)


def main():
    print("\n===  NL TEXT GENERATOR ===\n")

    topic = input("Enter topic: ")

    tone = classify_topic(topic)
    length = decide_length(topic)

    result = generate_paragraph(topic, tone, length)

    print("\n--- GENERATED OUTPUT ---\n")
    print(result)


if __name__ == "__main__":
    main()