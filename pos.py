def resolve_ambiguity(prev_tag, target_word, probabilities):

    scores = {}

    for tag in ["NOUN", "VERB"]:

        transition = probabilities["transitions"][prev_tag][tag]

        emission = probabilities["emissions"][tag][target_word]

        scores[tag] = transition * emission

    winning_tag = max(scores, key=scores.get)

    return (winning_tag, scores[winning_tag])


# Given probabilities
probabilities = {
    "transitions": {
        "DET": {
            "NOUN": 0.75,
            "VERB": 0.07
        }
    },
    "emissions": {
        "NOUN": {
            "book": 0.015
        },
        "VERB": {
            "book": 0.003
        }
    }
}

# Function call
result = resolve_ambiguity("DET", "book", probabilities)

print(result)