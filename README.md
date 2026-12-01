<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Om Thakkar | Cybersecurity Portfolio</title>
  <style>
    :root {
      --bg: #0b0f17;
      --card: #131a26;
      --border: #233044;
      --accent: #38bdf8;
      --green: #22c55e;
      --text: #e2e8f0;
      --muted: #94a3b8;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      padding: 2rem 1rem;
    }
    .container { max-width: 900px; margin: 0 auto; }
    header {
      text-align: center;
      padding: 2.5rem 1.5rem;
      background: linear-gradient(145deg, #111827, #0f172a);
      border: 1px solid var(--border);
      border-radius: 16px;
      margin-bottom: 2rem;
    }
    h1 { font-size: 2.2rem; color: #fff; margin-bottom: 0.4rem; }
    .subtitle { color: var(--accent); font-weight: 600; margin-bottom: 0.8rem; }
    .bio { color: var(--muted); max-width: 650px; margin: 0 auto 1.2rem; }
    .links a {
      display: inline-block;
      margin: 0.3rem;
      padding: 0.5rem 1.1rem;
      border-radius: 8px;
      text-decoration: none;
      font-weight: 600;
      font-size: 0.9rem;
      background: var(--card);
      color: var(--text);
      border: 1px solid var(--border);
    }
    .links a:hover { border-color: var(--accent); color: var(--accent); }
    h2 { font-size: 1.35rem; margin-bottom: 1rem; color: #fff; }
    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 1rem;
      margin-bottom: 2rem;
    }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 1.3rem;
    }
    .card h3 { color: var(--accent); margin-bottom: 0.4rem; font-size: 1.1rem; }
    .card p { color: var(--muted); font-size: 0.92rem; margin-bottom: 0.8rem; }
    .card a { color: var(--green); text-decoration: none; font-weight: 600; font-size: 0.9rem; }
    .lab-box {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 1.5rem;
      margin-bottom: 2rem;
    }
    input, button {
      padding: 0.7rem 1rem;
      border-radius: 8px;
      border: 1px solid var(--border);
      font-size: 0.95rem;
    }
    input {
      width: 100%;
      background: #090d14;
      color: #fff;
      margin: 0.6rem 0 0.9rem;
    }
    button {
      background: var(--accent);
      color: #090d14;
      font-weight: 700;
      cursor: pointer;
      margin-right: 0.5rem;
      margin-bottom: 0.8rem;
    }
    button:hover { opacity: 0.9; }
    .output {
      background: #090d14;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.9rem;
      font-family: Consolas, monospace;
      font-size: 0.88rem;
      word-break: break-all;
      color: var(--green);
      white-space: pre-wrap;
    }
    footer { text-align: center; color: var(--muted); font-size: 0.85rem; margin-top: 2rem; }
  </style>
</head>
<body>
  <div class="container">
    <header>
      <h1>Om Thakkar</h1>
      <div class="subtitle">Aspiring Cybersecurity Engineer • Class 11 Student</div>
      <p class="bio">
        Building hands-on foundations in defensive & offensive security, cryptography, and Python security automation from Vadodara, India.
      </p>
      <div class="links">
        <a href="https://github.com" target="_blank">GitHub (@omthakkar-sec)</a>
        <a href="https://tryhackme.com/p/omthakk26" target="_blank">TryHackMe Profile</a>
      </div>
    </header>

    <h2>Featured Security Projects</h2>
    <div class="grid">
      <div class="card">
        <h3>Password Strength Checker</h3>
        <p>Python CLI tool evaluating password length, character complexity, and common breached credentials.</p>
        <a href="https://github.com/password-strength-checker" target="_blank">View Source on GitHub →</a>
      </div>
      <div class="card">
        <h3>SHA-256 Integrity Verifier</h3>
        <p>Python command-line utility computing cryptographic digests to detect file tampering and corruption.</p>
        <a href="https://github.com/sha256-integrity-verifier" target="_blank">View Source on GitHub →</a>
      </div>
    </div>

    <h2>Education & Cybersecurity Training</h2>
    <div class="grid">
      <div class="card">
        <h3>Harvard CS50 Cybersecurity</h3>
        <p>Studying authentication security, cryptography, network defenses, and software vulnerabilities.</p>
        <a href="https://harvard.edu" target="_blank">Course Syllabus →</a>
      </div>
      <div class="card">
        <h3>TryHackMe Security Labs</h3>
        <p>Completed Advent of Cyber 2026 Day 1, Snow Trail Forensics, and Pre-Security defensive/offensive labs.</p>
        <a href="https://tryhackme.com/p/omthakk26" target="_blank">Verify Badges →</a>
      </div>
    </div>

    <h2>Lab 1: Password Strength & SHA-256 Generator</h2>
    <div class="lab-box">
      <p style="color: var(--muted); font-size: 0.92rem;">
        Evaluate password strength and compute its real-time <strong>SHA-256 cryptographic digest</strong> locally via the browser Web Crypto API:
      </p>
      <input type="text" id="secInput" placeholder="Type a password or message to analyze..." oninput="analyzeInput()" />
      <div class="output" id="strengthOut">Strength: Waiting for input...</div>
      <div class="output" id="hashOut" style="margin-top: 0.6rem; color: var(--accent);">SHA-256: —</div>
    </div>

    <h2>Lab 2: Caesar Cipher & Brute-Force Cracker</h2>
    <div class="lab-box">
      <p style="color: var(--muted); font-size: 0.92rem;">
        Encrypt a secret message with a shift key (e.g., Shift 3) or run an automated <strong>25-key brute-force attack</strong> to crack unknown ciphertext:
      </p>
      <input type="text" id="cipherInput" placeholder="Enter message or ciphertext (e.g., Khoor Zruog)..." />
      <div>
        <button onclick="encryptCaesar()">Encrypt (Shift +3)</button>
        <button onclick="crackCaesar()" style="background: #22c55e;">Brute-Force Crack (All 25 Keys)</button>
      </div>
      <div class="output" id="cipherOut" style="color: var(--accent);">Output will appear here...</div>
    </div>

    <footer>
      Built by Om Thakkar • Hosted on GitHub Pages
    </footer>
  </div>

  <script>
    async function analyzeInput() {
      const val = document.getElementById('secInput').value;
      const strengthOut = document.getElementById('strengthOut');
      const hashOut = document.getElementById('hashOut');

      if (!val) {
        strengthOut.textContent = 'Strength: Waiting for input...';
        hashOut.textContent = 'SHA-256: —';
        return;
      }

      let score = 0;
      if (val.length >= 12) score += 2;
      else if (val.length >= 8) score += 1;
      if (/[A-Z]/.test(val)) score++;
      if (/[a-z]/.test(val)) score++;
      if (/[0-9]/.test(val)) score++;
      if (/[^A-Za-z0-9]/.test(val)) score++;

      const labels = ['VERY WEAK', 'WEAK', 'WEAK', 'MODERATE', 'MODERATE', 'STRONG', 'VERY STRONG'];
      strengthOut.textContent = `Strength: ${labels[score]} (${score}/6) | Length: ${val.length} chars`;

      const encoder = new TextEncoder();
      const data = encoder.encode(val);
      const hashBuffer = await crypto.subtle.digest('SHA-256', data);
      const hashArray = Array.from(new Uint8Array(hashBuffer));
      const hashHex = hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
      hashOut.textContent = `SHA-256: ${hashHex}`;
    }

    function shiftText(str, shift) {
      return str.replace(/[a-zA-Z]/g, char => {
        const base = char <= 'Z' ? 65 : 97;
        return String.fromCharCode(((char.charCodeAt(0) - base + shift + 26) % 26) + base);
      });
    }

    function encryptCaesar() {
      const txt = document.getElementById('cipherInput').value;
      if (!txt) return;
      document.getElementById('cipherOut').textContent = `Encrypted (Shift +3): ${shiftText(txt, 3)}`;
    }

    function crackCaesar() {
      const txt = document.getElementById('cipherInput').value;
      if (!txt) return;
      let lines = ['--- Brute-Force Cryptanalysis Results ---'];
      for (let k = 1; k <= 25; k++) {
        lines.push(`Key ${String(k).padStart(2, '0')}: ${shiftText(txt, -k)}`);
      }
      document.getElementById('cipherOut').textContent = lines.join('\n');
    }
  </script>
</body>
</html>
