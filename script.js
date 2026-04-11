
// =======================
// TOP GAIN / LOSS DATA
// =======================

const topGain = [
    "2025-01-15 - +3.45%", 
    "2025-01-10 - +2.87%", 
    "2025-01-08 - +2.50%", 
    "2025-01-05 - +2.30%", 
    "2025-01-03 - +2.10%"
];

const topLoss = [
    "2025-01-12 - -2.15%", 
    "2025-01-09 - -1.92%", 
    "2025-01-06 - -1.80%", 
    "2025-01-02 - -1.50%", 
    "2025-01-01 - -1.20%"
];

// Render Gain List
const gainList = document.getElementById("top-gain");
topGain.forEach(item => {
    let li = document.createElement("li");
    li.textContent = item;
    li.style.color = "green";
    gainList.appendChild(li);
});

// Render Loss List
const lossList = document.getElementById("top-loss");
topLoss.forEach(item => {
    let li = document.createElement("li");
    li.textContent = item;
    li.style.color = "red";
    lossList.appendChild(li);
});


// =======================
// STOCK API + CHART
// =======================

const API_KEY = "YOUR_API_KEY_HERE";

document.getElementById("searchBtn")?.addEventListener("click", () => {
    const symbol = document.getElementById("stockInput").value.toUpperCase();
    if (symbol) fetchStock(symbol);
});

let chart;

// FETCH STOCK DATA (CLEAN VERSION)
async function fetchStock(symbol) {
    try {
        const url = `https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=${symbol}&apikey=${API_KEY}`;

        const response = await fetch(url);
        const data = await response.json();

        const stock = data["Global Quote"];

        if (!stock) {
            alert("Invalid symbol or API limit reached");
            return;
        }

        const price = parseFloat(stock["05. price"]);

        document.getElementById("stockName").innerText = symbol;
        document.getElementById("price").innerText = price;
        document.getElementById("open").innerText = stock["02. open"];
        document.getElementById("high").innerText = stock["03. high"];
        document.getElementById("low").innerText = stock["04. low"];

        const change = parseFloat(stock["09. change"]);
        document.getElementById("change").innerText = change;

        document.getElementById("change").style.color =
            change >= 0 ? "green" : "red";

        generateMockChart(price);

    } catch (error) {
        console.log(error);
    }
}

// MOCK CHART DATA (SAFE + WORKING)
function generateMockChart(currentPrice) {
    let labels = [];
    let prices = [];

    for (let i = 20; i >= 1; i--) {
        labels.push("T-" + i);
        let variation = (Math.random() - 0.5) * 2;
        prices.push(currentPrice + variation);
    }

    renderChart(labels, prices);
}

// CHART RENDER
function renderChart(labels, prices) {
    const ctx = document.getElementById("stockChart").getContext("2d");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "line",
        data: {
            labels,
            datasets: [{
                label: "Stock Trend (Simulated)",
                data: prices,
                borderColor: "blue",
                fill: false,
                tension: 0.3
            }]
        }
    });
}