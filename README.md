<h1 align="center">Velik Cyber Toolkit</h1>

<h3 align="center">
Python • Defensive Cybersecurity • Networking • Linux • OSINT • AI Automation
</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20Linux%20%7C%20macOS-success?style=flat-square" />
  <img src="https://img.shields.io/badge/Focus-Defensive%20Security-007acc?style=flat-square" />
  <img src="https://img.shields.io/badge/Project-Portfolio%20Ready-orange?style=flat-square" />
</p>

---

## 🧠 About

**Velik Cyber Toolkit** is a defensive Python toolkit built for practical learning and portfolio demonstration.

It combines networking diagnostics, log analysis, basic security checks, IOC extraction, IP/subnet analysis, hashing, password checks, reporting, and AI-assisted investigation prompts.

The project is focused on **legal, ethical, and defensive use only**.

---

## 🚀 Why This Project Is Useful

This repository shows real technical skills that are important for junior IT, Python, Linux, SOC, and cybersecurity roles:

- structured Python project architecture;
- CLI application development;
- networking fundamentals;
- log analysis;
- defensive security thinking;
- clean code organization;
- reporting and documentation;
- AI-assisted workflow understanding.

---

## ⚙️ Features

### 🖥 System Information

```bash
py main.py system
```

Shows OS, hostname, architecture, Python version, current user, and CPU information.

---

### 🌐 DNS Lookup

```bash
py main.py dns github.com
```

Resolves a domain name to IP addresses.

---

### 📡 Ping Diagnostics

```bash
py main.py ping github.com
```

Checks basic network connectivity.

---

### 🔎 Safe Port Check

```bash
py main.py ports github.com --ports 80,443
```

Checks selected ports only.  
For safety, the tool limits the number of ports per run.

---

### 🧾 HTTP Headers

```bash
py main.py headers https://github.com
```

Displays HTTP response headers.

---

### 🛡 Web Security Headers Check

```bash
py main.py security-headers https://github.com
```

Checks for common defensive web security headers:

- Strict-Transport-Security
- Content-Security-Policy
- X-Frame-Options
- X-Content-Type-Options
- Referrer-Policy
- Permissions-Policy

---

### 🔐 Password Strength Check

```bash
py main.py password "MyStrongPassword123!"
```

Checks password strength locally.  
The password is not stored and not sent anywhere.

---

### 🧬 Hash Generator

```bash
py main.py hash "hello" --algorithm sha256
```

Supported algorithms:

- MD5
- SHA1
- SHA256
- SHA512

---

### 📂 Log Analyzer

```bash
py main.py log sample_logs\example.log
```

Finds suspicious keywords in logs:

- failed
- denied
- unauthorized
- error
- warning
- critical
- timeout
- refused

---

### 🧩 IOC Extractor

```bash
py main.py ioc sample_logs\example.log
```

Extracts defensive indicators from text/log files:

- IPv4 addresses
- Domains
- URLs
- Emails
- Hashes

---

### 🌍 IP Information

```bash
py main.py ip-info 8.8.8.8
```

Shows whether an IP address is private, global, loopback, multicast, reserved, and more.

---

### 🧮 Subnet Calculator

```bash
py main.py subnet 192.168.1.0/24
```

Shows network address, broadcast address, netmask, prefix length, total addresses, usable hosts, first host, and last host.

---

### 📊 Report Generator

Generate JSON report:

```bash
py main.py report system --format json --output reports\system_report
```

Generate Markdown report from log analysis:

```bash
py main.py report log --input sample_logs\example.log --format md --output reports\log_report
```

Generate IOC report:

```bash
py main.py report ioc --input sample_logs\example.log --format json --output reports\ioc_report
```

---

### 🤖 AI Investigation Prompt Helper

```bash
py main.py ai-prompt --input sample_logs\example.log
```

Builds a clean AI prompt for defensive technical analysis.

---

## 🛠 Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,bash,linux,docker,mysql,postgres,git,github,vscode" />
</p>

- **Python**
- **Bash**
- **Linux / Windows Terminal**
- **Networking**
- **Logs**
- **Defensive Security**
- **AI Automation**
- **Clean CLI Architecture**

---

## 📁 Project Structure

```text
velik-cyber-toolkit/
│
├── main.py
├── README.md
├── requirements.txt
├── pyproject.toml
├── Dockerfile
├── LICENSE
├── CHANGELOG.md
│
├── src/
│   └── cyber_toolkit/
│       ├── ai_helper.py
│       ├── banner.py
│       ├── dns_tools.py
│       ├── ioc_extractor.py
│       ├── ip_tools.py
│       ├── log_analyzer.py
│       ├── net_tools.py
│       ├── report_generator.py
│       ├── security_headers.py
│       ├── security_tools.py
│       ├── system_info.py
│       ├── utils.py
│       └── web_tools.py
│
├── sample_logs/
│   └── example.log
│
├── docs/
│   ├── COMMANDS.md
│   └── PORTFOLIO_NOTES.md
│
├── tests/
│   └── test_security_tools.py
│
└── .github/
    └── workflows/
        └── python-tests.yml
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/velik541/velik-cyber-toolkit.git
cd velik-cyber-toolkit
```

Run:

```bash
py main.py --help
```

On Linux/macOS:

```bash
python3 main.py --help
```

---

## 🧪 Run Tests

```bash
py -m unittest discover tests
```

---

## 🐳 Docker Usage

Build:

```bash
docker build -t velik-cyber-toolkit .
```

Run:

```bash
docker run --rm velik-cyber-toolkit system
```

---

## 🔐 Ethical Notice

This project is designed for:

- personal learning;
- defensive security;
- authorized diagnostics;
- log analysis;
- portfolio demonstration.

Do not use this project against systems without permission.

---

## 🧠 Engineering Mindset

This project follows several important principles:

- **Security by Design**
- **Readable Code**
- **Local Analysis First**
- **No Data Collection**
- **Clear Documentation**
- **Expandable Architecture**

---

## 📌 Roadmap

Planned improvements:

- richer terminal UI;
- CSV/HTML report export;
- more log detection rules;
- local AI integration;
- SQLite history storage;
- simple dashboard;
- more unit tests.

---

## 👨‍💻 Author

Created by **Velik** as a practical Python, cybersecurity, networking, Linux, and AI automation portfolio project.

---

<p align="center">
  <b>Think deeply. Build clearly. Secure everything.</b>
</p>
