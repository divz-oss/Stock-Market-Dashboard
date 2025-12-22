// Replace these arrays with the real top gain/loss values from Python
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

// Get the HTML <ul> elements
const gainList = document.getElementById("top-gain");
const lossList = document.getElementById("top-loss");

// Populate top gain days
topGain.forEach(item => {
    let li = document.createElement("li");
    li.textContent = item;
    gainList.appendChild(li);
});

// Populate top loss days
topLoss.forEach(item => {
    let li = document.createElement("li");
    li.textContent = item;
    lossList.appendChild(li);
});
