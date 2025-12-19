import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

// GLOBAL STATE
let scene, camera, renderer, carMesh;

document.addEventListener('DOMContentLoaded', () => {
    init3D();
    initCharts();
});

// --- 1. THREE.JS 3D CAR SETUP ---
function init3D() {
    const container = document.getElementById('canvas-container');
    
    // Scene
    scene = new THREE.Scene();
    scene.fog = new THREE.FogExp2(0x050505, 0.02);

    // Camera
    camera = new THREE.PerspectiveCamera(50, container.clientWidth / container.clientHeight, 0.1, 1000);
    camera.position.set(5, 3, 5);

    // Renderer
    renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    renderer.setSize(container.clientWidth, container.clientHeight);
    renderer.setPixelRatio(window.devicePixelRatio);
    container.appendChild(renderer.domElement);

    // Controls (Orbit)
    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.autoRotate = true;
    controls.autoRotateSpeed = 0.5;

    // Lights
    const ambientLight = new THREE.AmbientLight(0xffffff, 0.5);
    scene.add(ambientLight);
    
    const spotLight = new THREE.SpotLight(0x3b82f6, 10);
    spotLight.position.set(5, 10, 5);
    spotLight.castShadow = true;
    scene.add(spotLight);

    // PLACEHOLDER CAR (Futuristic Box Shape)
    const geometry = new THREE.BoxGeometry(2, 0.8, 4);
    const material = new THREE.MeshStandardMaterial({ 
        color: 0x111111, 
        roughness: 0.2, 
        metalness: 0.8 
    });
    carMesh = new THREE.Mesh(geometry, material);
    scene.add(carMesh);

    // Add glowing wheels (visual flair)
    const wheelGeo = new THREE.CylinderGeometry(0.4, 0.4, 0.2, 32);
    const wheelMat = new THREE.MeshBasicMaterial({ color: 0x333333 });
    const wheel1 = new THREE.Mesh(wheelGeo, wheelMat); wheel1.position.set(1.1, -0.2, 1.2); wheel1.rotation.z = Math.PI/2;
    const wheel2 = new THREE.Mesh(wheelGeo, wheelMat); wheel2.position.set(-1.1, -0.2, 1.2); wheel2.rotation.z = Math.PI/2;
    const wheel3 = new THREE.Mesh(wheelGeo, wheelMat); wheel3.position.set(1.1, -0.2, -1.2); wheel3.rotation.z = Math.PI/2;
    const wheel4 = new THREE.Mesh(wheelGeo, wheelMat); wheel4.position.set(-1.1, -0.2, -1.2); wheel4.rotation.z = Math.PI/2;
    carMesh.add(wheel1, wheel2, wheel3, wheel4);

    // Grid Floor
    const gridHelper = new THREE.GridHelper(20, 20, 0x333333, 0x111111);
    scene.add(gridHelper);

    // Animation Loop
    function animate() {
        requestAnimationFrame(animate);
        controls.update();
        renderer.render(scene, camera);
    }
    animate();

    // Resize Handler
    window.addEventListener('resize', () => {
        camera.aspect = container.clientWidth / container.clientHeight;
        camera.updateProjectionMatrix();
        renderer.setSize(container.clientWidth, container.clientHeight);
    });
}

// --- 2. CHART.JS SENSORS ---
function initCharts() {
    // Voltage Chart (Data from VH_000015)
    const ctxV = document.getElementById('voltageChart').getContext('2d');
    new Chart(ctxV, {
        type: 'line',
        data: {
            labels: ['10:00', '10:05', '10:10', '10:15', '10:20', '10:25'],
            datasets: [{
                label: 'Voltage',
                data: [11.8, 11.7, 11.6, 11.5, 11.4, 11.4], // Anomaly data
                borderColor: '#ef4444',
                backgroundColor: 'rgba(239, 68, 68, 0.1)',
                fill: true,
                tension: 0.4
            }]
        },
        options: {
            responsive: true,
            plugins: { legend: { display: false } },
            scales: { y: { grid: { color: '#333' } }, x: { display: false } }
        }
    });

    // RPM Gauge (Doughnut chart hack)
    const ctxR = document.getElementById('rpmGauge').getContext('2d');
    new Chart(ctxR, {
        type: 'doughnut',
        data: {
            labels: ['RPM', 'Max'],
            datasets: [{
                data: [2450, 5550], // 2450 / 8000 max
                backgroundColor: ['#3b82f6', '#333'],
                borderWidth: 0,
                circumference: 270,
                rotation: 225
            }]
        },
        options: { cutout: '80%', plugins: { tooltip: { enabled: false }, legend: { display: false } } }
    });
}

// --- 3. UI LOGIC ---
window.switchTab = function(tabId) {
    document.querySelectorAll('.view-section').forEach(el => el.classList.remove('active'));
    document.getElementById(`tab-${tabId}`).classList.add('active');
    
    document.querySelectorAll('.menu-item').forEach(el => el.classList.remove('active'));
    event.currentTarget.classList.add('active');
}
