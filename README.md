# Real-Time Automated Log Monitor & Threat Detection System

A hands-on, production-simulated Security Operations Center (SOC) automation tool built in Python. This project mimics real-world enterprise infrastructure defense by parsing server access logs sequentially, dynamically highlighting threat vectors, and executing automated incident responses.

---

## 🚀 Key Features
* **One-Click Execution:** Includes an integrated Windows Batch launcher (`Run_Project.bat`) so users can experience the complete simulation instantly without typing console instructions.
* **Deterministic Log Processing:** Uses a highly reliable log stream processor to capture and read system log entries.
* **Visual Identity Extraction:** Parses incoming server records to isolate and expose the attacker's source network IP address.
* **Incident Response Automation:** Triggers high-priority visual alerts and deploys simulated automated firewall blocks when malicious thresholds are crossed.

---

## 🛠️ Tech Stack & Concepts
* **Language:** Python 3.x
* **Deployment/Automation:** Windows Batch Scripting (`.bat`)
* **Core Modules:** `time`, `os`, `datetime` (Built-in standard library)
* **Engineering Principles:** Sequential data pipelines, stream I/O parsing, rule-based signature tracking, log analysis.

---

## 📁 Repository Structure
```text
├── log_monitor.py      # Core Python security logic & log analyzer
├── Run_Project.bat     # Automated one-click script launcher
└── README.md           # Project documentation and guide
```

---

## 📋 How to Run the Project (Zero-Setup Guide)

### 🔹 For Windows Users (Easiest)
1. **Clone or Download** this repository folder to your machine.
2. Locate the file named **`Run_Project.bat`**.
3. **Double-click** the file. 
4. A styled console will launch, boot up the security monitor, auto-inject a simulated threat vector, and trigger the security response sequence entirely on autopilot!

### 🔹 For Mac / Linux Users
1. Open your terminal window and navigate to the project repository folder:
   ```bash
   cd Path/To/Log-Monitor-Project
   ```
2. Launch the script directly using Python:
   ```bash
   python log_monitor.py
   ```

---

## 🛑 Safety Disclaimer

> [!IMPORTANT]
> **Educational Purpose Only:** This repository is developed strictly for educational research, threat behavior simulations, and defensive portfolio demonstration purposes. The automation logic utilizes a sandboxed log context (`server_access.log`) and does not interact with active operational operating system firewalls or true network adapters without deliberate scaling.

---

## 📄 License
This project is open-source and licensed under the MIT License.
