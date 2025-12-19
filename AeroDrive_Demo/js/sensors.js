// document.addEventListener('DOMContentLoaded', () => {
//     initSensorCharts();
// });

// function initSensorCharts() {
//     createMiniChart('chart-voltage', [12.5, 12.3, 12.0, 11.7, 11.4, 11.2], '#ef4444');
//     createMiniChart('chart-brake-temp', [85, 90, 95, 98, 102, 98], '#f59e0b');
//     createMiniChart('chart-oil', [42, 41, 40, 39, 38, 38], '#3b82f6');
//     createMiniChart('chart-rpm', [1500, 1600, 1550, 1520, 1540, 1540], '#22c55e');
// }

// function createMiniChart(canvasId, data, color) {
//     const ctx = document.getElementById(canvasId).getContext('2d');
//     new Chart(ctx, {
//         type: 'line',
//         data: {
//             labels: ['', '', '', '', '', ''],
//             datasets: [{
//                 data: data,
//                 borderColor: color,
//                 backgroundColor: `${color}33`,
//                 fill: true,
//                 tension: 0.4,
//                 pointRadius: 0
//             }]
//         },
//         options: {
//             responsive: true,
//             maintainAspectRatio: false,
//             plugins: { legend: { display: false } },
//             scales: {
//                 x: { display: false },
//                 y: { display: false }
//             }
//         }
//     });
// }

// function loadVehicleData() {
//     const vehicleId = document.getElementById('vehicle-select').value;
//     console.log('Loading data for:', vehicleId);
//     // Here you would fetch from your ML pipeline data
// }

let voltageChart;

document.addEventListener('DOMContentLoaded', () => {
    initSensorCharts();
    
    // 1. LIVE DATA STREAMING SIMULATION
    setInterval(() => {
        updateLiveValues();
    }, 2000);
});

function initSensorCharts() {
    // Save reference to update later
    voltageChart = createMiniChart('chart-voltage', [12.5, 12.3, 12.0, 11.7, 11.4, 11.2], '#ef4444');
    createMiniChart('chart-brake-temp', [85, 90, 95, 98, 102, 98], '#f59e0b');
    createMiniChart('chart-oil', [42, 41, 40, 39, 38, 38], '#3b82f6');
    createMiniChart('chart-rpm', [1500, 1600, 1550, 1520, 1540, 1540], '#22c55e');
}

function updateLiveValues() {
    // Jitter Math: Current Value +/- Random 0.1
    const voltEl = document.querySelector('.sensor-value.danger');
    let currentVolt = parseFloat(voltEl.innerText);
    let newVolt = (currentVolt + (Math.random() * 0.2 - 0.1)).toFixed(1);
    
    // Update Text
    voltEl.innerText = `${newVolt} V`;

    // Update Chart (Shift left, push new)
    if(voltageChart) {
        const data = voltageChart.data.datasets[0].data;
        data.shift();
        data.push(newVolt);
        voltageChart.update('none'); // 'none' for smooth no-animation update
    }
}

function createMiniChart(canvasId, data, color) {
    const ctx = document.getElementById(canvasId).getContext('2d');
    return new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['', '', '', '', '', ''],
            datasets: [{
                data: data,
                borderColor: color,
                backgroundColor: `${color}33`,
                fill: true,
                tension: 0.4,
                pointRadius: 0
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            scales: { x: { display: false }, y: { display: false } }
        }
    });
}

