document.getElementById('prediction-form').addEventListener('submit', async function(e) {
    e.preventDefault();

    const btnText = document.querySelector('#submit-btn span');
    const loader = document.getElementById('loader');
    const resultContainer = document.getElementById('result-container');
    
    // UI state loading
    btnText.style.display = 'none';
    loader.style.display = 'block';
    resultContainer.style.display = 'none';

    // Gather form data
    const formData = new FormData(e.target);
    const data = Object.fromEntries(formData.entries());
    
    // Convert string inputs to numbers
    for (let key in data) {
        data[key] = Number(data[key]);
    }

    try {
        const response = await fetch('/predict', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });

        const result = await response.json();

        if (response.ok) {
            showResult(result);
        } else {
            alert('Error: ' + result.error);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Failed to connect to the prediction server. Ensure the backend is running.');
    } finally {
        // Reset UI loading state
        btnText.style.display = 'block';
        loader.style.display = 'none';
    }
});

function showResult(data) {
    const resultContainer = document.getElementById('result-container');
    const resultCard = document.getElementById('result-card');
    const circle = document.getElementById('score-circle');
    const percentageText = document.getElementById('risk-percentage');
    const resultText = document.getElementById('result-text');

    resultContainer.style.display = 'flex';
    
    // The model outputs prediction (1 for high risk, 0 for low risk) and probability
    const probPercentage = Math.round(data.probability * 100);
    
    // Animate the circle chart
    setTimeout(() => {
        circle.setAttribute('stroke-dasharray', `${probPercentage}, 100`);
    }, 100);
    
    percentageText.textContent = `${probPercentage}%`;

    // Apply styles based on risk level
    resultCard.className = 'result-card glass-effect'; // reset classes
    
    if (data.prediction === 1) {
        resultCard.classList.add('high-risk');
        resultText.textContent = 'High Risk of Heart Disease Detected';
    } else {
        resultCard.classList.add('low-risk');
        resultText.textContent = 'Low Risk. Heart Profile appears normal.';
    }

    // Scroll to results smoothly
    resultContainer.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

function resetForm() {
    document.getElementById('prediction-form').reset();
    document.getElementById('result-container').style.display = 'none';
    document.getElementById('score-circle').setAttribute('stroke-dasharray', '0, 100');
    window.scrollTo({ top: 0, behavior: 'smooth' });
}
