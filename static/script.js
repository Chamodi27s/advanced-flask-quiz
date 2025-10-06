let timeLeft = 15;
let timerInterval;

window.onload = () => {
    startTimer();

    document.querySelectorAll(".option-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            clearInterval(timerInterval);
            const answer = btn.innerText;
            document.getElementById("answerInput").value = answer;

            const correctAnswer = document.getElementById("correctAnswer").value;
            if (answer === correctAnswer) btn.classList.add("correct");
            else {
                btn.classList.add("wrong");
                document.querySelectorAll(".option-btn").forEach(b => {
                    if (b.innerText === correctAnswer) b.classList.add("correct");
                });
            }

            setTimeout(() => document.getElementById("quizForm").submit(), 700);
        });
    });
};

function startTimer() {
    clearInterval(timerInterval);
    timeLeft = 15;
    const timerElement = document.getElementById("timer");
    timerElement.innerText = `Time Left: ${timeLeft}s`;

    timerInterval = setInterval(() => {
        timeLeft--;
        timerElement.innerText = `Time Left: ${timeLeft}s`;
        if (timeLeft <= 0) document.getElementById("quizForm").submit();
    }, 1000);
}
