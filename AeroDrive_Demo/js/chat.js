// document.addEventListener('DOMContentLoaded', () => {
//     // Initial AI Message
//     setTimeout(() => {
//         addChatMessage('ai', '🚨 Alert: I detected a **Battery Voltage anomaly** (11.2V). There is a 65% probability of failure within 7 days.');
//     }, 1000);
// });

// function sendMessage() {
//     const input = document.getElementById('chat-input');
//     const text = input.value.trim();
//     if (!text) return;

//     addChatMessage('user', text);
//     input.value = '';

//     // Simulate AI response
//     setTimeout(() => {
//         addChatMessage('ai', 'Based on the sensor data, I recommend scheduling a battery inspection soon. Shall I find nearby service centers?');
//     }, 1200);
// }

// function addChatMessage(sender, text) {
//     const feed = document.getElementById('chat-feed');
//     const div = document.createElement('div');
//     div.className = `chat-msg ${sender}`;
//     div.innerHTML = text;
//     feed.appendChild(div);
//     feed.scrollTop = feed.scrollHeight;
// }

// document.getElementById('chat-input').addEventListener('keypress', (e) => {
//     if (e.key === 'Enter') sendMessage();
// });

document.addEventListener('DOMContentLoaded', () => {
    // 5. Global Toast Notification (Proactive)
    setTimeout(() => {
        document.getElementById('toast').classList.add('show');
        // Hide after 5 seconds
        setTimeout(() => document.getElementById('toast').classList.remove('show'), 5000);
    }, 2000);

    // Initial AI Message
    setTimeout(() => {
        addChatMessage('ai', `
            🚨 <strong>Alert Detected:</strong> Battery Voltage Anomaly (11.2V).
            <div class="chat-widget">
                <div class="widget-title">ML Prediction</div>
                <div class="widget-row">
                    <span>Probability</span>
                    <span style="color: #ef4444">65% High</span>
                </div>
                <div class="widget-row">
                    <span>Est. Failure</span>
                    <span>3-7 Days</span>
                </div>
            </div>
        `);
    }, 1500);
});

function sendMessage() {
    const input = document.getElementById('chat-input');
    const text = input.value.trim();
    if (!text) return;

    addChatMessage('user', text);
    input.value = '';

    // 2. THINKING STATE
    showTyping();

    setTimeout(() => {
        hideTyping();
        
        // 4. RICH WIDGETS (Map Integration)
        if(text.toLowerCase().includes("book") || text.toLowerCase().includes("urgent")) {
            addChatMessage('ai', `
                I've located the nearest service center. It's 2.4km away.
                <div class="chat-widget">
                    <div class="widget-title">Suggested Appointment</div>
                    <div class="widget-row">
                        <span>Hero Center</span>
                        <span>Today, 4 PM</span>
                    </div>
                    <!-- 6. Map Visual -->
                    <div class="widget-map">
                        <img src="https://media.wired.com/photos/59269cd37034dc5f91bec0f1/master/pass/GoogleMapTA.jpg">
                        <i class="fa-solid fa-location-dot map-pin"></i>
                    </div>
                    <button style="width:100%; margin-top:10px; background:#22c55e; color:white; border:none; padding:8px; border-radius:6px; cursor:pointer;" onclick="alert('Booking Confirmed!')">Confirm Booking</button>
                </div>
            `);
        } else {
            addChatMessage('ai', "I am analyzing your telemetry data in real-time. Voltage fluctuations are irregular.");
        }
    }, 2000); // 2 second thinking delay
}

function showTyping() {
    const feed = document.getElementById('chat-feed');
    // Check if exists first
    if(!document.getElementById('typing-indicator')) {
        const div = document.createElement('div');
        div.id = 'typing-indicator';
        div.className = 'typing-indicator';
        div.innerHTML = '<div class="dot"></div><div class="dot"></div><div class="dot"></div>';
        feed.appendChild(div);
        div.style.display = 'flex';
        feed.scrollTop = feed.scrollHeight;
    }
}

function hideTyping() {
    const el = document.getElementById('typing-indicator');
    if(el) el.remove();
}

function addChatMessage(sender, html) {
    const feed = document.getElementById('chat-feed');
    const div = document.createElement('div');
    div.className = `chat-msg ${sender}`;
    div.innerHTML = html;
    feed.appendChild(div);
    feed.scrollTop = feed.scrollHeight;
}
