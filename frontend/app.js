const canvas = document.getElementById("floorplan-canvas");
const ctx = canvas.getContext("2d");

const fileInput = document.getElementById("floorplan-input");
const ssidInput = document.getElementById("ssid-input");
const clearBtn = document.getElementById("clear-btn");
const exportBtn = document.getElementById("export-btn");
const list = document.getElementById("measurements-list");
const hint = document.getElementById("canvas-hint");

let img = null;
let points = [];

// Ajustar canvas automaticamente
function resize() {
  canvas.width = canvas.parentElement.clientWidth;
  canvas.height = canvas.parentElement.clientHeight;
  draw();
}
window.addEventListener("resize", resize);

// Carregar a planta
fileInput.addEventListener("change", event => {
  const file = event.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = e => {
    img = new Image();
    img.onload = () => {
      hint.style.display = "none";
      resize();
    };
    img.src = e.target.result;
  };
  reader.readAsDataURL(file);
});

// Clique na planta → medir
canvas.addEventListener("click", async event => {
  if (!img) return alert("Carregue uma planta.");

  const rect = canvas.getBoundingClientRect();
  const x = event.clientX - rect.left;
  const y = event.clientY - rect.top;

  const payload = {
    x: Math.round(x),
    y: Math.round(y),
    ssid_target: ssidInput.value.trim() || null
  };

  const res = await fetch("/api/measurements", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(payload)
  });

  if (!res.ok) {
    const msg = await res.json();
    alert(msg.detail || "Erro ao medir");
    return;
  }

  const m = await res.json();
  points.push(m);
  addToList(m);
  draw();
});

// Adicionar item na lista lateral
function addToList(m) {
  const li = document.createElement("li");
  li.textContent = `${m.timestamp} | ${m.ssid} | ${m.signal_dbm} dBm | (${m.canvas_x},${m.canvas_y})`;
  list.appendChild(li);
}

// Limpar medições
clearBtn.addEventListener("click", async () => {
  await fetch("/api/measurements", {method: "DELETE"});
  points = [];
  list.innerHTML = "";
  draw();
});

// Exportar CSV
exportBtn.addEventListener("click", () => {
  window.location.href = "/api/export";
});

// Desenhar planta e pontos
function draw() {
  ctx.clearRect(0, 0, canvas.width, canvas.height);

  if (img) {
    ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
  }

  ctx.fillStyle = "red";
  for (const p of points) {
    ctx.beginPath();
    ctx.arc(p.canvas_x, p.canvas_y, 4, 0, Math.PI * 2);
    ctx.fill();
  }
}

resize();

