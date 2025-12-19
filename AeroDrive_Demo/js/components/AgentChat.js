export function renderAgentChat(containerId) {
    const container = document.getElementById(containerId);
    
    // Initial Render Structure
    container.innerHTML = `
        <div class="agent-header">
            <div class="agent-icon"><i class="fa-solid fa-sparkles"></i></div>
            <div>
                <div style="font-weight: 600; font-size: 14px;">Vehicle Diagnostic Agent</div>
                <div style="font-size: 11px; color: var(--text-muted);">Model: Random Forest v2.4 (Balanced)</div>
            </div>
        </div>

        <div class="chat-feed" id="chat-feed">
            <!-- Messages go here -->
        </div>

        <div class="chat-input-container">
            <input type="text" class="chat-input" placeholder="Ask about vehicle status..." id="agent-input">
        </div>
    `;

    // 1. Simulate Proactive Alert (The "Agentic" part)
    setTimeout(() => {
        addMessage("ai", `
            <strong>Alert Detected:</strong> I've analyzed the telemetry for VH_001847. 
            <br>There is a <strong>65% probability of battery failure</strong> within 7 days.
            <div class="widget-card">
                <div style="font-size: 12px; color: #aaa; margin-bottom: 5px;">FAILURE PREDICTION</div>
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <span style="font-weight: 600;">Battery Voltage</span>
                    <span style="color: #ef4444; font-weight: 700;">11.2 V</span>
                </div>
                <div style="width: 100%; background: #333; height: 4px; border-radius: 2px; margin-top: 8px;">
                    <div style="width: 35%; background: #ef4444; height: 100%;"></div>
                </div>
            </div>
        `);
    }, 1000);

    // Event Listener for Input
    document.getElementById('agent-input').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            const text = e.target.value;
            addMessage("user", text);
            e.target.value = '';
            
            // Simulate AI Processing
            setTimeout(() => {
                if(text.toLowerCase().includes("urgent")) {
                    addMessage("ai", "Yes, it is urgent. The voltage has dropped below the 11.5V safety threshold for 3 consecutive starts. I recommend scheduling service immediately to avoid a roadside breakdown.");
                } else {
                    addMessage("ai", "I'm analyzing that. Currently, all other systems (Brake, Engine) are nominal. Only the battery voltage is anomalous.");
                }
            }, 1200);
        }
    });
}

function addMessage(sender, html) {
    const feed = document.getElementById('chat-feed');
    const div = document.createElement('div');
    div.className = `msg ${sender}`;
    div.innerHTML = html;
    feed.appendChild(div);
    feed.scrollTop = feed.scrollHeight;
}
