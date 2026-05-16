document.getElementById('analyze-btn').addEventListener('click', async () => {
    const text = document.getElementById('feedback-input').value;
    const btn = document.getElementById('analyze-btn');
    const results = document.getElementById('results-container');
    const badge = document.getElementById('sentiment-badge');
    const list = document.getElementById('improvement-list');

    if (!text.trim()) return alert("Please enter some feedback.");

    // Loading
    btn.innerText = "Processing NLP Engine...";
    btn.disabled = true;

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text })
        });

        const data = await response.json();

        // Update UI
        results.style.display = 'block';
        badge.innerText = data.sentiment;
        badge.className = `sentiment-badge ${data.sentiment.toLowerCase()}`;
        document.getElementById('confidence-val').innerText = data.confidence + "%";

        // Update list
        list.innerHTML = "";
        data.insights.forEach(insight => {
            const li = document.createElement('li');
            li.innerText = insight;
            list.appendChild(li);
        });

        results.scrollIntoView({ behavior: 'smooth' });

    } catch (error) {
        alert("Error: AI engine unreachable.");
    } finally {
        btn.innerText = "Analyze Sentiment";
        btn.disabled = false;
    }
});
