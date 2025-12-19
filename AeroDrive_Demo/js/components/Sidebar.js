export function renderSidebar(containerId) {
    const container = document.getElementById(containerId);
    container.innerHTML = `
        <div style="margin-bottom: 40px; display: flex; align-items: center; gap: 10px;">
            <i class="fa-solid fa-layer-group" style="color: #3b82f6; font-size: 24px;"></i>
            <span style="font-family: 'Space Grotesk'; font-weight: 700; font-size: 20px;">AeroDrive</span>
        </div>

        <nav style="display: flex; flex-direction: column; gap: 10px;">
            <div class="nav-item active" style="padding: 12px; background: rgba(59, 130, 246, 0.1); border-radius: 12px; color: #3b82f6; cursor: pointer;">
                <i class="fa-solid fa-gauge-high" style="width: 24px;"></i> Dashboard
            </div>
            <div class="nav-item" style="padding: 12px; color: #94a3b8; cursor: pointer;">
                <i class="fa-solid fa-robot" style="width: 24px;"></i> AI Agents
            </div>
            <div class="nav-item" style="padding: 12px; color: #94a3b8; cursor: pointer;">
                <i class="fa-solid fa-car" style="width: 24px;"></i> Fleet View
            </div>
            <div class="nav-item" style="padding: 12px; color: #94a3b8; cursor: pointer;">
                <i class="fa-solid fa-chart-pie" style="width: 24px;"></i> Analytics
            </div>
        </nav>
    `;
}
