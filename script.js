const Keyboard = window.SimpleKeyboard.default;

let downTime = 0;
let lastUpTime = 0;
let activeInput = "username";
window.isKeyDown = false; 
let isLocked = false; // NEW: The security master switch

// 1. Keyboard Initialization
const myKeyboard = new Keyboard({
  onKeyPress: button => onKeyPress(button),
  onKeyReleased: button => onKeyReleased(button),
  layout: {
    default: [
      "q w e r t y u i o p",
      "a s d f g h j k l",
      "z x c v b n m {bksp}",
      "{space} {enter}"
    ]
  },
  display: {
    "{space}": "SPACE",
    "{bksp}": "DELETE",
    "{enter}": "ENTER"
  }
});

document.querySelectorAll(".input").forEach(input => {
  input.addEventListener("focus", () => { activeInput = input.id; });
});

// 2. KeyPress Logic
function onKeyPress(button) {
  // If the session is locked or key is repeating, do nothing
  if (isLocked || window.isKeyDown) return; 
  window.isKeyDown = true;

  downTime = performance.now(); 
  let flightTime = lastUpTime ? (downTime - lastUpTime).toFixed(2) : 0;
  
  let inputEl = document.getElementById(activeInput);
  
  if (button === "{bksp}") {
    inputEl.value = inputEl.value.slice(0, -1);
  } else if (button === "{space}") {
    inputEl.value += " ";
  } else if (button !== "{enter}") {
    inputEl.value += button;
  }

  window.currentFlight = flightTime;
}

// 3. KeyReleased Logic
let currentDwells = [];
let currentFlights = [];

function onKeyReleased(button) {
  if (isLocked) return; // Stop processing if locked
  window.isKeyDown = false; 

  let upTime = performance.now(); 
  let dwellTime = (upTime - downTime).toFixed(2);
  lastUpTime = upTime;

  const viewer = document.getElementById("csv-viewer");
  const displayBtn = button === "{space}" ? "SPACE" : button;
  const newEntry = `\n${displayBtn}, ${dwellTime}, ${window.currentFlight}`;
  viewer.innerText += newEntry;
  
  viewer.scrollTop = viewer.scrollHeight;

  // Trigger AI Security Check
  checkSecurity(dwellTime, window.currentFlight);
}

// 4. The AI Bridge & Active Protection
function checkSecurity(dwell, flight) {
    currentDwells.push(parseFloat(dwell));
    currentFlights.push(parseFloat(flight));

    if (currentDwells.length >= 10) {
        console.log("AI is verifying identity...");
        
        fetch('http://127.0.0.1:5000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ dwells: currentDwells, flights: currentFlights })
        })
        .then(res => res.json())
        .then(data => {
            if (data.prediction === 1) {
                // ACTIVATE LOCKOUT
                isLocked = true; 
                
                alert("⚠️ SECURITY BREACH: Anomalous behavior detected. Session Locked.");
                
                // Professional Lock Screen UI
                document.body.innerHTML = `
                    <div style="background:#000; color:#ff0000; height:100vh; display:flex; 
                                flex-direction:column; justify-content:center; align-items:center; font-family:monospace;">
                        <h1 style="font-size:3.5rem; text-shadow: 0 0 10px red; border: 4px solid red; padding: 20px;">[ ACCESS DENIED ]</h1>
                        <p style="font-size:1.5rem; color: #fff; margin-top: 20px;">Biometric Signature Mismatch Detected</p>
                        <p style="color: #666;">Unauthorized session termination executed.</p>
                        <button onclick="location.reload()" style="margin-top:30px; padding:15px 30px; background:red; color:white; border:none; font-weight:bold; cursor:pointer; letter-spacing: 2px;">RE-AUTHENTICATE</button>
                    </div>`;
            } else {
                console.log("Identity Verified: Authorized User");
            }
        })
        .catch(err => console.error("Flask Server Error:", err));
        
        currentDwells = [];
        currentFlights = [];
    }
}

// 5. Download Logic
document.getElementById('download-btn').addEventListener('click', () => {
    const rawData = document.getElementById("csv-viewer").innerText;
    const blob = new Blob([rawData], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.setAttribute('href', url);
    a.setAttribute('download', 'behavioral_raw_capture.csv');
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
});