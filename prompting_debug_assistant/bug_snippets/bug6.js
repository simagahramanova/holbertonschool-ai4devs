function highestScore(scores) {
    if (scores.length === 0) {
        throw new Error("scores must not be empty");
    }

    const orderedScores = scores.sort();
    return orderedScores[orderedScores.length - 1];
}

function showTopScore(scores) {
    const topScore = highestScore(scores);
    console.log("Top score:", topScore);
}

const quizScores = [72, 95, 88, 61, 100];
showTopScore(quizScores);
