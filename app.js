// State variables
let kenarA = 0;
let kenarB = 0;
let kenarC = 0;
let isRunning = false;
let currentQuestion = ""; // "EDGE" or "VALUE"
let selectedEdge = "";    // "A", "B", or "C"

// DOM Elements
const flagBtn = document.getElementById("flagBtn");
const stopBtn = document.getElementById("stopBtn");
const statusDot = document.getElementById("statusDot");
const statusText = document.getElementById("statusText");

const valA = document.getElementById("valA");
const valB = document.getElementById("valB");
const valC = document.getElementById("valC");

const pandaWrapper = document.getElementById("pandaWrapper");
const speechBubble = document.getElementById("speechBubble");

const stageInputBar = document.getElementById("stageInputBar");
const inputQuestion = document.getElementById("inputQuestion");
const stageInputField = document.getElementById("stageInputField");
const stageInputSubmit = document.getElementById("stageInputSubmit");

const consoleLog = document.getElementById("consoleLog");

// Event Listeners
flagBtn.addEventListener("click", startSimulation);
stopBtn.addEventListener("click", stopSimulation);
stageInputSubmit.addEventListener("click", handleInputSubmit);
stageInputField.addEventListener("keyup", (e) => {
  if (e.key === "Enter") {
    handleInputSubmit();
  }
});

// Initialize Variables on load
updateVariablesUI();

// Tab switching logic for block viewer
function switchBlockTab(tabName) {
  const tabs = document.querySelectorAll(".tab");
  tabs.forEach(tab => tab.classList.remove("active"));
  
  if (tabName === 'main') {
    tabs[0].classList.add("active");
    document.getElementById("tab-content-main").style.display = "flex";
    document.getElementById("tab-content-function").style.display = "none";
  } else {
    tabs[1].classList.add("active");
    document.getElementById("tab-content-main").style.display = "none";
    document.getElementById("tab-content-function").style.display = "flex";
  }
}

// Start simulation
function startSimulation() {
  if (isRunning) return;
  
  isRunning = true;
  statusDot.classList.add("active");
  statusText.textContent = "Çalışıyor";
  
  // Adım 3: Oyunu Başlatma ve Temel Ayarlar (kenarA=5, kenarB=4, kenarC=3)
  kenarA = 5;
  kenarB = 4;
  kenarC = 3;
  updateVariablesUI();
  
  logMessage("Yeşil bayrağa tıklandı. Başlangıç değerleri atandı: A=5, B=4, C=3", "system");
  
  pandaSay("Merhaba! Değerleri değiştirmek için soruları yanıtla.", 3000);
  
  setTimeout(() => {
    if (!isRunning) return;
    askWhichEdge();
  }, 3000);
}

// Stop simulation
function stopSimulation() {
  if (!isRunning) return;
  
  isRunning = false;
  statusDot.classList.remove("active");
  statusText.textContent = "Durduruldu";
  
  // Hide speech bubble and input bar
  hideSpeechBubble();
  hideInputBar();
  
  // Clear the canvas
  drawTriangle(0, 0, 0);
  
  logMessage("Simülasyon durduruldu.", "error");
}

// Step 4: Ask which edge to change
function askWhichEdge() {
  currentQuestion = "EDGE";
  showInputBar("Hangi kenarı değiştirmek istersin? (A, B, C)");
  logMessage("Panda soruyor: Hangi kenarı değiştirmek istersin? (A, B, C)", "system");
}

// Step 4: Ask how much to add
function askHowMuch() {
  currentQuestion = "VALUE";
  showInputBar(`Kenar ${selectedEdge} için kaç eklemek istersin?`);
  logMessage(`Panda soruyor: Kenar ${selectedEdge} için kaç eklemek istersin?`, "system");
}

// Handle submit click or Enter key
function handleInputSubmit() {
  const input = stageInputField.value.trim();
  stageInputField.value = ""; // clear field
  
  if (!input) return;
  
  logMessage(`Girilen Yanıt: ${input}`, "user");
  
  if (currentQuestion === "EDGE") {
    const formatted = input.toUpperCase();
    if (formatted === "A" || formatted === "B" || formatted === "C") {
      selectedEdge = formatted;
      hideInputBar();
      askHowMuch();
    } else {
      pandaSay("Lütfen sadece A, B veya C yaz!", 2000);
      hideInputBar();
      setTimeout(() => {
        if (isRunning) askWhichEdge();
      }, 2000);
    }
  } else if (currentQuestion === "VALUE") {
    const value = parseFloat(input);
    if (!isNaN(value)) {
      // Modify variable
      if (selectedEdge === "A") kenarA += value;
      else if (selectedEdge === "B") kenarB += value;
      else if (selectedEdge === "C") kenarC += value;
      
      updateVariablesUI();
      logMessage(`Kenar ${selectedEdge} değeri ${value} kadar değiştirildi. Yeni değer: ${selectedEdge === "A" ? kenarA : selectedEdge === "B" ? kenarB : kenarC}`, "success");
      
      hideInputBar();
      
      // Step 5: Run Üçgen_Kontrol motor
      runTriangleControl();
    } else {
      pandaSay("Lütfen geçerli bir sayı girin!", 2000);
      hideInputBar();
      setTimeout(() => {
        if (isRunning) askHowMuch();
      }, 2000);
    }
  }
}

// Step 2 & 5: Run custom function Üçgen_Kontrol
function runTriangleControl() {
  logMessage("Üçgen_Kontrol motoru çalıştırılıyor...", "system");
  
  // Math logic: (A+B > C) ve (A+C > B) ve (B+C > A)
  const cond1 = (kenarA + kenarB) > kenarC;
  const cond2 = (kenarA + kenarC) > kenarB;
  const cond3 = (kenarB + kenarC) > kenarA;
  
  const isTriangle = cond1 && cond2 && cond3;
  
  // Visual tab highlight for function to show execution
  switchBlockTab('function');
  
  setTimeout(() => {
    if (isTriangle) {
      playTone('success');
      pandaSay("Üçgen oluştu!", 3000);
      logMessage("Sonuç: ÜÇGEN OLUŞTU! Değerler üçgen eşitsizliğini sağlıyor.", "success");
    } else {
      playTone('fail');
      pandaSay("Üçgen oluşmaz! Sayıları değiştir.", 3000);
      logMessage("Sonuç: ÜÇGEN OLUŞMAZ! Sayıları kontrol edin.", "error");
    }
    
    // Switch tab back to main flow after showing calculation result
    setTimeout(() => {
      if (!isRunning) return;
      switchBlockTab('main');
      askWhichEdge();
    }, 3000);
    
  }, 1000);
}

// Function to play sound using Web Audio API
function playTone(type) {
  try {
    const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
    
    if (type === 'success') {
      // Nice chime chord: C5 (523Hz) then E5 (659Hz)
      const osc1 = audioCtx.createOscillator();
      const gain1 = audioCtx.createGain();
      osc1.type = 'sine';
      osc1.frequency.setValueAtTime(523.25, audioCtx.currentTime);
      osc1.frequency.setValueAtTime(659.25, audioCtx.currentTime + 0.12);
      
      gain1.gain.setValueAtTime(0.25, audioCtx.currentTime);
      gain1.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.45);
      
      osc1.connect(gain1);
      gain1.connect(audioCtx.destination);
      
      osc1.start();
      osc1.stop(audioCtx.currentTime + 0.45);
    } else if (type === 'fail') {
      // Lower buzzing saw wave at 130Hz
      const osc1 = audioCtx.createOscillator();
      const gain1 = audioCtx.createGain();
      osc1.type = 'sawtooth';
      osc1.frequency.setValueAtTime(130, audioCtx.currentTime);
      osc1.frequency.linearRampToValueAtTime(80, audioCtx.currentTime + 0.35);
      
      gain1.gain.setValueAtTime(0.18, audioCtx.currentTime);
      gain1.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.35);
      
      const filter = audioCtx.createBiquadFilter();
      filter.type = 'lowpass';
      filter.frequency.setValueAtTime(450, audioCtx.currentTime);
      
      osc1.connect(filter);
      filter.connect(gain1);
      gain1.connect(audioCtx.destination);
      
      osc1.start();
      osc1.stop(audioCtx.currentTime + 0.35);
    }
  } catch (e) {
    console.error("Audio Context error:", e);
  }
}

// Helpers
function updateVariablesUI() {
  valA.textContent = kenarA;
  valB.textContent = kenarB;
  valC.textContent = kenarC;
  drawTriangle(kenarA, kenarB, kenarC);
}

function pandaSay(text, duration = 2000) {
  speechBubble.textContent = text;
  speechBubble.classList.add("visible");
  pandaWrapper.classList.add("talking");
  
  if (duration > 0) {
    setTimeout(() => {
      // Only hide if the bubble is still showing this message
      if (speechBubble.textContent === text) {
        hideSpeechBubble();
      }
    }, duration);
  }
}

function hideSpeechBubble() {
  speechBubble.classList.remove("visible");
  pandaWrapper.classList.remove("talking");
}

function showInputBar(question) {
  inputQuestion.textContent = question;
  stageInputBar.classList.add("active");
  stageInputField.focus();
}

function hideInputBar() {
  stageInputBar.classList.remove("active");
}

function logMessage(text, type = "system") {
  const entry = document.createElement("div");
  entry.className = `log-entry ${type}`;
  
  const now = new Date();
  const timeStr = `[${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}:${now.getSeconds().toString().padStart(2, '0')}]`;
  
  entry.textContent = `${timeStr} ${text}`;
  consoleLog.appendChild(entry);
  consoleLog.scrollTop = consoleLog.scrollHeight;
}

// Function to visualize the triangle on the canvas
function drawTriangle(a, b, c) {
  const canvas = document.getElementById("triangleCanvas");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  
  // Clear canvas
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  
  // If simulation is not running or variables are not initialized properly, don't draw
  if (!isRunning || a <= 0 || b <= 0 || c <= 0) {
    return;
  }
  
  // Find the longest side to use as base
  let edges = [
    { name: 'kenarA', len: a, color: '#3b82f6' },
    { name: 'kenarB', len: b, color: '#10b981' },
    { name: 'kenarC', len: c, color: '#f59e0b' }
  ];
  
  // Sort descending by length
  edges.sort((x, y) => y.len - x.len);
  
  const L1 = edges[0].len; // Longest (base)
  const L2 = edges[1].len; // Left side
  const L3 = edges[2].len; // Right side
  
  // Determine scale (longest side should map to e.g. 180 pixels for good fit)
  const maxPixels = 180;
  const scale = maxPixels / L1;
  
  const baseWidth = L1 * scale;
  const startX = (canvas.width - baseWidth) / 2;
  const endX = startX + baseWidth;
  const posY = 150; // position base vertically at y=150 (upper area of stage)
  
  // Check triangle inequality: L2 + L3 > L1
  const isTriangle = (L2 + L3) > L1;
  
  ctx.save();
  
  if (isTriangle) {
    // Math: Find top vertex coordinates relative to startX
    // Using law of cosines on base L1, left L2, right L3
    // x = (L2^2 + L1^2 - L3^2) / (2 * L1)
    const x = (L2*L2 + L1*L1 - L3*L3) / (2 * L1);
    const y = Math.sqrt(Math.max(0, L2*L2 - x*x));
    
    const topX = startX + x * scale;
    const topY = posY - y * scale;
    
    // Draw filled triangle
    ctx.beginPath();
    ctx.moveTo(startX, posY);
    ctx.lineTo(endX, posY);
    ctx.lineTo(topX, topY);
    ctx.closePath();
    
    ctx.fillStyle = 'rgba(34, 197, 94, 0.15)';
    ctx.fill();
    
    // Draw edges
    ctx.lineWidth = 4;
    ctx.lineJoin = 'round';
    
    // Base edge
    ctx.strokeStyle = edges[0].color;
    ctx.beginPath();
    ctx.moveTo(startX, posY);
    ctx.lineTo(endX, posY);
    ctx.stroke();
    
    // Left edge
    ctx.strokeStyle = edges[1].color;
    ctx.beginPath();
    ctx.moveTo(startX, posY);
    ctx.lineTo(topX, topY);
    ctx.stroke();
    
    // Right edge
    ctx.strokeStyle = edges[2].color;
    ctx.beginPath();
    ctx.moveTo(endX, posY);
    ctx.lineTo(topX, topY);
    ctx.stroke();
    
    // Draw vertices (dots)
    ctx.fillStyle = '#1e293b';
    ctx.lineWidth = 2;
    const vertices = [[startX, posY], [endX, posY], [topX, topY]];
    vertices.forEach(v => {
      ctx.beginPath();
      ctx.arc(v[0], v[1], 5, 0, 2 * Math.PI);
      ctx.fill();
      ctx.strokeStyle = '#ffffff';
      ctx.stroke();
    });
    
    // Draw labels
    ctx.font = 'bold 12px sans-serif';
    ctx.fillStyle = '#1e293b';
    ctx.textAlign = 'center';
    
    // Base label
    ctx.fillText(`${edges[0].name.replace('kenar', 'Kenar ')}: ${edges[0].len}`, (startX + endX) / 2, posY + 20);
    // Left label
    ctx.fillText(`${edges[1].name.replace('kenar', 'Kenar ')}: ${edges[1].len}`, (startX + topX) / 2 - 25, (posY + topY) / 2);
    // Right label
    ctx.fillText(`${edges[2].name.replace('kenar', 'Kenar ')}: ${edges[2].len}`, (endX + topX) / 2 + 25, (posY + topY) / 2);
    
  } else {
    // Triangle does not form! Draw broken segments
    ctx.lineWidth = 4;
    ctx.lineCap = 'round';
    
    // Draw base (longest)
    ctx.strokeStyle = '#ef4444';
    ctx.beginPath();
    ctx.moveTo(startX, posY);
    ctx.lineTo(endX, posY);
    ctx.stroke();
    
    // Draw left segment (angled at 20 degrees)
    const leftAngle = 20 * Math.PI / 180;
    const leftLength = L2 * scale;
    const leftEndX = startX + leftLength * Math.cos(leftAngle);
    const leftEndY = posY - leftLength * Math.sin(leftAngle);
    
    ctx.strokeStyle = '#f97316';
    ctx.beginPath();
    ctx.moveTo(startX, posY);
    ctx.lineTo(leftEndX, leftEndY);
    ctx.stroke();
    
    // Draw right segment (angled at 160 degrees)
    const rightAngle = 160 * Math.PI / 180;
    const rightLength = L3 * scale;
    const rightEndX = endX + rightLength * Math.cos(rightAngle);
    const rightEndY = posY - rightLength * Math.sin(rightAngle);
    
    ctx.strokeStyle = '#f97316';
    ctx.beginPath();
    ctx.moveTo(endX, posY);
    ctx.lineTo(rightEndX, rightEndY);
    ctx.stroke();
    
    // Draw warning dashed line between endpoints to show the gap
    ctx.lineWidth = 2;
    ctx.strokeStyle = '#ef4444';
    ctx.setLineDash([4, 4]);
    ctx.beginPath();
    ctx.moveTo(leftEndX, leftEndY);
    ctx.lineTo(rightEndX, rightEndY);
    ctx.stroke();
    ctx.setLineDash([]); // Reset dash
    
    // Draw endpoints
    ctx.fillStyle = '#ef4444';
    const endpoints = [[leftEndX, leftEndY], [rightEndX, rightEndY]];
    endpoints.forEach(ep => {
      ctx.beginPath();
      ctx.arc(ep[0], ep[1], 4, 0, 2 * Math.PI);
      ctx.fill();
    });
    
    // Draw labels
    ctx.font = 'bold 12px sans-serif';
    ctx.fillStyle = '#ef4444';
    ctx.textAlign = 'center';
    
    // Base label
    ctx.fillText(`${edges[0].name.replace('kenar', 'Kenar ')}: ${edges[0].len}`, (startX + endX) / 2, posY + 20);
    // Left label
    ctx.fillText(`${edges[1].name.replace('kenar', 'Kenar ')}: ${edges[1].len}`, (startX + leftEndX) / 2 - 25, (posY + leftEndY) / 2 - 5);
    // Right label
    ctx.fillText(`${edges[2].name.replace('kenar', 'Kenar ')}: ${edges[2].len}`, (endX + rightEndX) / 2 + 25, (posY + rightEndY) / 2 - 5);
    
    // Warning text
    ctx.font = 'italic bold 11px sans-serif';
    ctx.fillStyle = '#ef4444';
    ctx.fillText("Kenarlar Birleşmiyor!", (startX + endX) / 2, posY - 40);
  }
  
  ctx.restore();
}
