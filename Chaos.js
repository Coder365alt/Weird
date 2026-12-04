// chaos.js - Extra weirdness module

// 1. Guilt-trip the user when they switch browser tabs
const originalTitle = document.title;
window.addEventListener('blur', () => {
  document.title = "👁️ COME BACK. WE MISS YOU. 👁️";
});
window.addEventListener('focus', () => {
  document.title = originalTitle;
});

// 2. Web Audio API Alien Theremin Sound (triggers on any button click)
const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
function playWeirdBeep() {
  if (audioCtx.state === 'suspended') audioCtx.resume();
  
  const osc = audioCtx.createOscillator();
  const gain = audioCtx.createGain();
  
  osc.type = ['sine', 'sawtooth', 'square', 'triangle'][Math.floor(Math.random() * 4)];
  osc.frequency.setValueAtTime(Math.random() * 600 + 150, audioCtx.currentTime);
  osc.frequency.exponentialRampToValueAtTime(Math.random() * 1200 + 50, audioCtx.currentTime + 0.3);
  
  gain.gain.setValueAtTime(0.1, audioCtx.currentTime);
  gain.gain.exponentialRampToValueAtTime(0.001, audioCtx.currentTime + 0.3);
  
  osc.connect(gain);
  gain.connect(audioCtx.destination);
  
  osc.start();
  osc.stop(audioCtx.currentTime + 0.3);
}

document.querySelectorAll('button').forEach(btn => {
  btn.addEventListener('click', playWeirdBeep);
});

// 3. Slowly tilt the entire webpage slightly every few seconds
let angle = 0;
setInterval(() => {
  angle = (Math.random() - 0.5) * 4; // Tilts between -2 and +2 degrees
  document.body.style.transition = "transform 2s ease-in-out";
  document.body.style.transform = `rotate(${angle}deg)`;
}, 4000);

// 4. Secret Keyboard Code: Type "void" anywhere on the page
let keyHistory = "";
window.addEventListener('keydown', (e) => {
  keyHistory += e.key.toLowerCase();
  if (keyHistory.includes("void")) {
    keyHistory = "";
    activateVoidMode();
  }
  if (keyHistory.length > 10) keyHistory = keyHistory.slice(-10);
});

function activateVoidMode() {
  alert("⚠️ THE VOID HAS ACKNOWLEDGED YOU ⚠️");
  document.body.style.fontFamily = "Wingdings, Webdings, fantasy";
  const secretZone = document.getElementById('secret-zone');
  if (secretZone) {
    secretZone.innerHTML = "<p style='color:#ff00ff; font-size:2rem;'>👁️ ALL TEXT IS NOW ANCIENT RUNES 👁️</p>";
  }
}
