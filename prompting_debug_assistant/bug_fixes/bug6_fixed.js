function highestScore(scores) {
    if (!Array.isArray(scores) || scores.length === 0) {
        throw new Error("scores must be a non-empty array");
    }

    const orderedScores = [...scores].sort((a, b) => a - b);
    return orderedScores[orderedScores.length - 1];
}

function showTopScore(scores) {
    const topScore = highestScore(scores);
    console.log("Top score:", topScore);
}

const quizScores = [72, 95, 88, 61, 100];
showTopScore(quizScores);
