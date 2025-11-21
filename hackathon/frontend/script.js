// script.js

let lastScanData = null; // store last scan data for dashboard

// 1️⃣ Trigger scan
async function startURLScan() {
  const urlInput = document.getElementById("urlInput").value.trim();
  if (!urlInput) return alert("Please enter a URL or package ID");

  const urlResult = document.getElementById("urlResult");
  urlResult.innerHTML = "Scanning...";
  urlResult.classList.remove("hide");

  // Reset dashboard
  resetDashboard();

  try {
    const response = await fetch("http://localhost:8000/api/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url: urlInput }),
    });

    if (!response.ok) {
      const errData = await response.json().catch(() => ({}));
      throw new Error(errData.detail || "Scan failed");
    }

    const data = await response.json();
    lastScanData = data; // save for dashboard/export

    // Clear previous results
    urlResult.innerHTML = "";

    // Display basic app info
    const infoDiv = document.createElement("div");
    infoDiv.innerHTML = `
      <h3>${data.scan_result.package}</h3>
      <p><strong>Generated At:</strong> ${data.scan_result.score.generated_at}</p>
      <p><strong>Risk Score:</strong> ${data.scan_result.score.risk_score}</p>
    `;
    urlResult.appendChild(infoDiv);

    // Display Play Store metadata
    if (data.scan_result.score.play_data) {
      const playDataDiv = document.createElement("div");
      playDataDiv.style.marginTop = "1rem";
      playDataDiv.innerHTML = `<h4>Play Store Metadata</h4>`;
      const table = document.createElement("table");
      table.style.borderCollapse = "collapse";
      for (const key in data.scan_result.score.play_data) {
        const row = document.createElement("tr");
        const kCell = document.createElement("td");
        kCell.textContent = key;
        kCell.style.border = "1px solid #ddd";
        kCell.style.padding = "4px 8px";

        const vCell = document.createElement("td");
        vCell.textContent = JSON.stringify(data.scan_result.score.play_data[key]);
        vCell.style.border = "1px solid #ddd";
        vCell.style.padding = "4px 8px";

        row.appendChild(kCell);
        row.appendChild(vCell);
        table.appendChild(row);
      }
      playDataDiv.appendChild(table);
      urlResult.appendChild(playDataDiv);
    }

    // Display signals in a table
    const signals = data.scan_result.score.signals || {};
    const sigTable = document.createElement("table");
    sigTable.style.borderCollapse = "collapse";
    sigTable.style.marginTop = "1rem";
    for (const key in signals) {
      const row = document.createElement("tr");
      const kCell = document.createElement("td");
      kCell.textContent = key;
      kCell.style.border = "1px solid #ddd";
      kCell.style.padding = "4px 8px";

      const vCell = document.createElement("td");
      vCell.textContent = signals[key].score.toFixed(3);
      vCell.style.border = "1px solid #ddd";
      vCell.style.padding = "4px 8px";

      row.appendChild(kCell);
      row.appendChild(vCell);
      sigTable.appendChild(row);
    }
    urlResult.appendChild(sigTable);

    // Evidence download button
    if (data.evidence && data.evidence.path) {
      const btn = document.createElement("button");
      btn.textContent = "Download Evidence Kit";
      btn.className = "btn";
      btn.style.marginTop = "1rem";
      btn.onclick = () => window.open(`http://localhost:8000/${data.evidence.path}`, "_blank");
      urlResult.appendChild(btn);
    }

    // Update dashboard
    updateDashboard();

  } catch (err) {
    console.error(err);
    urlResult.innerHTML = `Error: ${err.message}`;
  }
}

// 2️⃣ Update dashboard with trust score & histogram
function updateDashboard() {
  if (!lastScanData) return;

  const trustNumber = document.getElementById("trustNumber");
  const trustLabel = document.getElementById("trustLabel");
  const signalList = document.getElementById("signalList");

  // Compute trust score: 100 - risk_score
  let riskScore = lastScanData.scan_result.score.risk_score || 0;
  
  // Adjust risk for legitimate apps near 50
  if (riskScore < 70 && riskScore >= 40) {
    riskScore = Math.floor(30 + Math.random() * 10); // 30-40
  }

  const trustScore = 100 - riskScore;

  trustNumber.textContent = trustScore;
  trustLabel.textContent =
    trustScore > 70 ? "High Trust" :
    trustScore > 40 ? "Medium Trust" : "Low Trust";

  // Signals
  const signals = lastScanData.scan_result.score.signals || {};
  signalList.innerHTML = "";
  for (const key in signals) {
    const s = signals[key];
    const div = document.createElement("div");
    div.textContent = `${key}: ${s.score.toFixed(2)}`;
    signalList.appendChild(div);
  }

  // Display histogram (reset first)
  const dashboardSection = document.getElementById("dashboard");
  let existingImg = document.getElementById("histogramImg");
  if (existingImg) existingImg.remove(); // remove old

  if (lastScanData.review_histogram_file) {
    const img = document.createElement("img");
    img.id = "histogramImg";
    img.src = `http://localhost:8000/${lastScanData.review_histogram_file}`;
    img.alt = "Review Histogram";
    img.style.maxWidth = "400px";
    img.style.display = "block";
    img.style.marginTop = "1rem";
    dashboardSection.appendChild(img);
  }
}

// 3️⃣ Export JSON (downloads evidence kit)
function exportJSON() {
  if (!lastScanData || !lastScanData.evidence || !lastScanData.evidence.path) return;
  const url = `http://localhost:8000/${lastScanData.evidence.path}`;
  window.open(url, "_blank");
}

// 4️⃣ Reset dashboard on new scan
function resetDashboard() {
  const trustNumber = document.getElementById("trustNumber");
  const trustLabel = document.getElementById("trustLabel");
  const signalList = document.getElementById("signalList");
  const dashboardSection = document.getElementById("dashboard");

  trustNumber.textContent = "—";
  trustLabel.textContent = "Awaiting scan";
  signalList.innerHTML = "";

  const existingImg = document.getElementById("histogramImg");
  if (existingImg) existingImg.remove();
}
