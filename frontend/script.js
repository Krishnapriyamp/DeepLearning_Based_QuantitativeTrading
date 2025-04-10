document.getElementById('tradeBtn').addEventListener('click', async () => {
    const symbol = document.getElementById('stockSymbol').value.trim();
    const budget = document.getElementById('budget').value.trim();
    const resultDiv = document.getElementById('result');
  
    if (!symbol || !budget || isNaN(budget) || parseFloat(budget) <= 0) {
        resultDiv.innerText = 'Please enter a valid stock symbol and budget.';
        return;
    }
  
    try {
        const response = await fetch('http://127.0.0.1:5000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ stock: symbol, budget: parseFloat(budget) })
        });
  
        if (!response.ok) {
            throw new Error(`Server error: ${response.statusText}`);
        }
  
        const data = await response.json();
  
        if (!data || !data.stock || !data.current_price || !data.predicted_trend || !data.decision) {
            throw new Error("Invalid data received from server.");
        }
  
        // ✅ Store recommendation in localStorage
        localStorage.setItem('recommendationData', JSON.stringify({
            stock: data.stock,
            current_price: data.current_price,
            predicted_trend: data.predicted_trend,
            budget: data.budget,
            volume: data.volume || null,  // Handle optional volume
            decision: data.decision
        }));
  
        // ✅ Redirect to recommendation page
        window.location.href = "recommendation.html";
  
    } catch (error) {
        console.error('Error:', error);
        resultDiv.innerText = 'Failed to fetch trading recommendation. Please try again.';
    }
  });
  

/*
document.getElementById('tradeBtn').addEventListener('click', async () => {
  const symbol = document.getElementById('stockSymbol').value.trim();
  const budget = document.getElementById('budget').value.trim();
  const resultDiv = document.getElementById('result');

  if (!symbol || !budget) {
      resultDiv.innerText = 'Please enter a stock symbol and budget.';
      return;
  }

  try {
      const response = await fetch('http://127.0.0.1:5000/predict', { // 🚀 FIXED API path
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ stock: symbol, budget: parseFloat(budget) })
      });

      const data = await response.json();

      if (response.ok) {
          resultDiv.innerHTML = `
              <p><strong>Stock:</strong> ${data.stock}</p>
              <p><strong>Current Price:</strong> $${data.current_price.toFixed(2)}</p>
              <p><strong>Predicted Trend:</strong> ${data.predicted_trend.toFixed(4)}</p>
              <p><strong>Budget:</strong> $${data.budget.toFixed(2)}</p>
              <p><strong>Decision:</strong> ${data.decision.toUpperCase()}</p>
          `;
      } else {
          resultDiv.innerText = `Error: ${data.error}`;
      }
  } catch (error) {
      console.error('Error fetching trade recommendation:', error);
      resultDiv.innerText = 'An error occurred while fetching the recommendation.';
  }
});
*/