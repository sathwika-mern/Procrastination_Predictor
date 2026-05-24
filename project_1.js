const mlForm = document.getElementById('ml-prediction-form');
const resultDisplay = document.getElementById('ml-result-display');
const riskScoreElement = document.getElementById('risk-score');
const riskStatusElement = document.getElementById('risk-status');

mlForm.addEventListener('submit', async function(e) {
    e.preventDefault(); 

   
    const workPercent = document.getElementById('work-percent').value;
    const attendance = document.getElementById('attendance-percent').value;
    const prevTime = document.getElementById('prev-time').value;

    const requestData = {
        workPercent: workPercent,
        attendance: attendance,
        prevTime: prevTime
    };

    try {
        
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestData)
        });

        const result = await response.json();
        const predictedRisk = result.risk_score;

        
        resultDisplay.classList.remove('hidden');
        mlForm.classList.add('hidden'); 
        
        riskScoreElement.textContent = `${predictedRisk}%`;

        if (predictedRisk >= 70) {
            riskStatusElement.textContent = "High Risk: Intervention Required";
            riskScoreElement.style.color = "#ef4444"; 
            resultDisplay.style.borderColor = "#ef4444";
        } else if (predictedRisk >= 40) {
            riskStatusElement.textContent = "Moderate Risk: Monitor Closely";
            riskScoreElement.style.color = "#f59e0b"; 
            resultDisplay.style.borderColor = "#f59e0b";
        } else {
            riskStatusElement.textContent = "Low Risk: Highly Productive";
            riskScoreElement.style.color = "#10b981"; 
            resultDisplay.style.borderColor = "#10b981";
        }

    } catch (error) {
        console.error("Error:", error);
        alert("Make sure your Python server is running!");
        // 1. Create some "Unseen" Testing Data
// (In a real app, you would load this from your 1000-line CSV)
const testingData = [
    { input: { work: 0.35, attendance: 0.70, time: 0.40 }, actualRisk: 0.65 },
    { input: { work: 0.85, attendance: 0.90, time: 0.15 }, actualRisk: 0.15 },
    { input: { work: 0.10, attendance: 0.45, time: 0.75 }, actualRisk: 0.90 },
    { input: { work: 0.55, attendance: 0.85, time: 0.30 }, actualRisk: 0.48 },
    { input: { work: 0.98, attendance: 0.99, time: 0.05 }, actualRisk: 0.05 }
];

// 2. Write the Accuracy Function
function checkModelAccuracy(network, testData) {
    console.log("--- Running Accuracy Test ---");
    let totalError = 0;
    let correctGuesses = 0;
    const marginOfError = 10; // If the AI guesses within 10% of the real answer, we count it as "Correct"

    testData.forEach((item, index) => {
        // Ask the AI to guess
        const prediction = network.run(item.input);
        
        // Convert decimals to percentages (0-100)
        const predictedScore = Math.round(prediction.risk * 100);
        const actualScore = Math.round(item.actualRisk * 100);
        
        // Calculate the difference
        const difference = Math.abs(predictedScore - actualScore);
        totalError += difference;

        // Check if it's within our acceptable margin
        if (difference <= marginOfError) {
            correctGuesses++;
        }

        console.log(`Test ${index + 1}: AI Guessed ${predictedScore}% | Actual was ${actualScore}% | Off by: ${difference}%`);
    });

    // 3. Calculate Final Math
    const averageError = (totalError / testData.length).toFixed(1);
    const accuracyPercentage = ((correctGuesses / testData.length) * 100).toFixed(1);

    console.log("============================");
    console.log(`🎯 Overall Accuracy: ${accuracyPercentage}%`);
    console.log(`📉 Average Error: ±${averageError}%`);
    console.log("============================");
}

// 3. Run the test!
checkModelAccuracy(net, testingData);
    }
});
