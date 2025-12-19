// function switchTab(tabName) {
//     // Hide all tabs
//     document.querySelectorAll('.tab-content').forEach(tab => tab.classList.remove('active'));
//     document.querySelectorAll('.tab-item').forEach(item => item.classList.remove('active'));

//     // Show selected tab
//     document.getElementById(`tab-${tabName}`).classList.add('active');
//     document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
// }

// Wait for page to load
// --- INIT ---
// (Keep existing logic)
document.addEventListener('DOMContentLoaded', () => {
    initCharts();
});

// --- NAVIGATION ---
function switchTab(t) {
    document.querySelectorAll('.view-panel').forEach(p => p.classList.remove('active'));
    document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
    document.getElementById(`tab-${t}`).classList.add('active');
    
    // Highlight Button
    const btns = document.querySelectorAll('.nav-btn');
    if(t === 'home') btns[0].classList.add('active');
    if(t === 'telemetry') btns[1].classList.add('active');
    if(t === 'profile') btns[2].classList.add('active');
}

// --- SCANNER ---
function startScan() {
    const status = document.getElementById('scan-status');
    const scanner = document.getElementById('scanner');
    const nodes = document.querySelectorAll('.node');
    
    nodes.forEach(n => n.classList.remove('visible'));
    
    status.innerHTML = "Scanning System Nodes... <span style='color:#3b82f6'>Running</span>";
    document.querySelector('.scan-btn').disabled = true;
    document.querySelector('.scan-btn').style.opacity = '0.5';
    scanner.classList.add('scanning');

    setTimeout(() => {
        scanner.classList.remove('scanning');
        status.innerHTML = "Scan Complete: <span style='color:#ef4444'>1 Critical Alert</span>";
        document.querySelector('.scan-btn').disabled = false;
        document.querySelector('.scan-btn').style.opacity = '1';

        nodes.forEach(n => n.classList.add('visible'));
        showToast('CRITICAL: Front-Left Brake Overheat', 'danger');
    }, 3000);
}

function showToast(msg, type) {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `<i class="fa-solid fa-triangle-exclamation"></i> <span>${msg}</span>`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 4000);
}

// --- DEMO CHAT (5-6 Message Loop) ---
function startDemoChat() {
    const chatWindow = window.open("", "_blank", "width=500,height=700");
    
    const html = `
    <html>
    <head>
        <title>AeroDrive AI</title>
        <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" rel="stylesheet">
        <style>
            body { background: #0f172a; color: white; font-family: sans-serif; display: flex; flex-direction: column; height: 100vh; margin: 0; }
            .header { padding: 20px; background: #1e293b; border-bottom: 1px solid #334155; font-weight: bold; }
            .chat-area { flex: 1; padding: 20px; overflow-y: auto; display: flex; flex-direction: column; gap: 15px; }
            .msg { padding: 12px; border-radius: 8px; max-width: 80%; line-height: 1.4; animation: fadeIn 0.3s; }
            .msg.ai { background: #334155; align-self: flex-start; }
            .msg.user { background: #3b82f6; align-self: flex-end; }
            @keyframes fadeIn { from { opacity: 0; transform: translateY(10px); } to { opacity: 1; transform: translateY(0); } }
            .typing { font-style: italic; color: #94a3b8; font-size: 12px; margin-left: 10px; display: none; }
        </style>
    </head>
    <body>
        <div class="header"><i class="fa-solid fa-robot"></i> AeroDrive AI Assistant</div>
        <div class="chat-area" id="feed"></div>
        <div class="typing" id="typing">AI is typing...</div>
        <script>
            const feed = document.getElementById('feed');
            const typing = document.getElementById('typing');
            
            const conversation = [
                { role: 'ai', text: "Hello Keshav. I detected a critical anomaly in the front-left brake system (162°C). How can I assist?" },
                { role: 'user', text: "What is causing this overheat?" },
                { role: 'ai', text: "Diagnostics indicate a stuck caliper piston, causing continuous friction. This requires manual inspection." },
                { role: 'user', text: "Is it safe to drive home?" },
                { role: 'ai', text: "Negative. Continuing to drive may cause brake failure or fire. I recommend towing." },
                { role: 'user', text: "Okay, please book a service appointment." },
                { role: 'ai', text: "I have scheduled a priority service at Tesla Pune Service Center for tomorrow at 10:00 AM. Towing has been alerted." }
            ];

            let index = 0;

            function playNext() {
                if(index >= conversation.length) return;
                
                const msg = conversation[index];
                
                // Simulate typing delay for AI
                if(msg.role === 'ai') {
                    typing.style.display = 'block';
                    setTimeout(() => {
                        typing.style.display = 'none';
                        addMsg(msg.role, msg.text);
                        index++;
                        setTimeout(playNext, 1500); // User "reads" then replies
                    }, 1000);
                } else {
                    // User replies "instantly" for demo flow
                    setTimeout(() => {
                        addMsg(msg.role, msg.text);
                        index++;
                        playNext();
                    }, 1500);
                }
            }

            function addMsg(role, text) {
                feed.innerHTML += '<div class="msg '+role+'">'+text+'</div>';
                feed.scrollTop = feed.scrollHeight;
            }

            // Start Conversation
            setTimeout(playNext, 500);
        </script>
    </body>
    </html>
    `;
    chatWindow.document.write(html);
}

// --- CHARTS ---
function initCharts() {
    new Chart(document.getElementById('brakeChart'), { type: 'line', data: { labels: ['10:00','10:10','10:20'], datasets: [{ label: 'Temp', data: [90, 130, 162], borderColor: '#ef4444' }] }, options: { responsive: true, maintainAspectRatio: false } });
    new Chart(document.getElementById('voltageChart'), { type: 'line', data: { labels: ['10:00','10:10','10:20'], datasets: [{ label: 'Volts', data: [12.2, 11.8, 11.4], borderColor: '#f59e0b' }] }, options: { responsive: true, maintainAspectRatio: false } });
    new Chart(document.getElementById('rpmChart'), { type: 'bar', data: { labels: ['Idle','City','Highway'], datasets: [{ label: 'RPM', data: [900, 2500, 4000], backgroundColor: '#3b82f6' }] }, options: { responsive: true, maintainAspectRatio: false } });
}
