def highest_scores(scores):
    if not scores:
        raise ValueError("scores must not be empty")

    ordered_scores = scores.sort()
    return ordered_scores[-1]


def show_top_score(scores):
    top_score = highest_scores(scores)
    print("Top score:", top_score)


quiz_scores = [72, 95, 88, 61, 100]
show_top_score(quiz_scores)
