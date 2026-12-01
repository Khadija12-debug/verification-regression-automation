# Automated Verification Regression Suite & Log Parser

## 📌 Project Overview
This project is a Python-based software infrastructure tool designed for Digital Design Verification environments. In hardware verification, engineers must run thousands of simulations across various test cases and random seeds to ensure a chip design is bug-free. 

Manually running these tests and checking individual log files is highly inefficient. This framework automates the entire process—orchestrating simulations, parsing output logs, and generating dynamic HTML summary reports to identify failing scenarios instantly.

*Note: This repository includes a `fake_sim.py` script that simulates hardware simulation output (Pass/Fail logs) so the automation framework can be demonstrated and tested without needing a commercial EDA simulator (like Synopsys VCS or Cadence Xcelium).*

## 🚀 Features
- **Test Orchestration:** Automatically loops through a defined list of tests and random seeds.
- **Log Management:** Captures and stores simulation output into individual, organized log files (`/logs`).
- **Automated Log Parsing:** Scans generated logs for specific keywords (e.g., `TEST_PASSED`, `UVM_ERROR`) to determine the simulation status.
- **Dynamic Reporting:** Generates a clean, human-readable HTML dashboard (`/reports/regression_report.html`) summarizing pass/fail rates and isolating failing seeds for debugging.

## 🛠️ Technologies Used
- **Python 3** (Standard libraries: `os`, `subprocess`, `random`)
- **HTML/CSS** (For report generation)
- **Git/GitHub** (Version control)

## 📂 Project Structure
```text
Verification-Automation/
│
├── sim/
│   └── fake_sim.py          # Simulates a hardware testbench (generates logs)
│
├── logs/                    # Auto-generated simulation log files
│
├── reports/                 # Auto-generated HTML summary reports
│
├── regression.py            # The main automation and parsing script
│
└── README.md                # Project documentation

⚙️ How to Run (Quick Start)
Anyone can test this framework with a single command. Open your terminal in the root directory and run:

bash
python regression.py
What happens next:

The script will simulate 15 test runs (3 tests x 5 seeds).

It will generate 15 log files in the /logs folder.

It will parse the logs and create an HTML report in the /reports folder.

Open reports/regression_report.html in any web browser to view the dashboard.

🧠 Why this matters for Verification
As a Software Engineer, this project demonstrates the ability to bridge software infrastructure with hardware verification methodologies. It highlights skills in automation, file I/O, subprocess management, and scalable test architecture—core competencies required for building UVM (Universal Verification Methodology) testbenches and CI/CD regression pipelines in the semiconductor industry.

Author: Khadija Javed | Software Engineer | Aspiring Design Verification Engineer