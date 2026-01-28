const examples = {
    1: { sepal_length: 5.1, sepal_width: 3.5, petal_length: 1.4, petal_width: 0.2 },
    2: { sepal_length: 5.7, sepal_width: 2.8, petal_length: 4.1, petal_width: 1.3 },
    3: { sepal_length: 6.7, sepal_width: 3.0, petal_length: 5.2, petal_width: 2.3 }
};

// Fill example values
function fillExample(num) {
    const ex = examples[num];
    document.getElementById('sepal_length').value = ex.sepal_length;
    document.getElementById('sepal_width').value = ex.sepal_width;
    document.getElementById('petal_length').value = ex.petal_length;
    document.getElementById('petal_width').value = ex.petal_width;
}

// Handle form submit
document.getElementById('predictionForm').addEventListener('submit', async function (e) {
    e.preventDefault();

    document.getElementById('error').textContent = '';
    document.getElementById('result').style.display = 'none';

    const features = [
        parseFloat(sepal_length.value),
        parseFloat(sepal_width.value),
        parseFloat(petal_length.value),
        parseFloat(petal_width.value)
    ];

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ features })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        displayResult(data);

    } catch (err) {
        document.getElementById('error').textContent = err.message;
    }
});

// Display result
function displayResult(data) {
    document.getElementById('result').style.display = 'block';
    document.getElementById('predictedClass').textContent = data.prediction;

    // Probabilities
    const probBars = document.getElementById('probBars');
    probBars.innerHTML = '';

    if (data.probabilities) {
        for (const [name, prob] of Object.entries(data.probabilities)) {
            probBars.innerHTML += `<p>${name}: ${(prob * 100).toFixed(2)}%</p>`;
        }
    }

    // Input features
    const inputDiv = document.getElementById('inputValues');
    inputDiv.innerHTML = '';
    for (const [name, val] of Object.entries(data.input_features)) {
        inputDiv.innerHTML += `<p>${name}: ${val} cm</p>`;
    }
}