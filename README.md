# SmartPortScanner
Developed an advanced multi-threaded network port scanner in Python capable of scanning 1000+ ports with real-time progress tracking. Implemented service detection via banner grabbing, risk classification, and automated report generation (TXT/JSON), simulating industry tools like Nmap.

# 🌐 SmartPortScanner - Advanced Network Port Scanner & Service Detector

## 📌 Description

I developed SmartPortScanner as a Python-based tool to analyze network systems by scanning open ports and identifying running services. This project focuses on multi-threaded port scanning, banner grabbing, and basic risk assessment to simulate real-world network scanning tools. The goal is to understand network security, service detection, and vulnerability awareness.

---

## 🚀 Features

✔️ I can scan target IP or domain 🌐
✔️ I can detect open ports using multi-threading ⚡
✔️ I can identify running services using banner grabbing 🔍
✔️ I can assign risk levels to open ports ⚠️
✔️ Generates professional scan reports (TXT & JSON) 📊
✔️ Real-time scanning progress display ⏳
✔️ CLI-based fast and easy-to-use interface 💻

---

## 🛠️ Technologies Used

* Python
* Socket Programming
* Multi-threading (`concurrent.futures`)
* JSON & File Handling

---

## 📂 Project Structure

```
SmartPortScanner/
│── main.py        # Main program
│── scanner.py     # Port scanning logic
│── banner.py      # Service detection (banner grabbing)
│── utils.py       # Risk classification
│── report.py      # Report generation
```

---

## ⚙️ Installation & Setup

1. Install Python (3.x)
2. Clone the repository or download files
3. (Optional) Install dependencies:

```
pip install colorama
```

---

## ▶️ How to Run

```
python main.py
```

---

## 🖥️ Usage

* I run the program
* I enter target IP or domain
* The tool scans 1000+ ports using multi-threading
* It detects open ports and running services
* It assigns risk levels to detected ports
* I view the generated professional report

---

## 📊 Output

* Displays open ports with service and risk level
* Generates:

  * `scan_report_target.txt`
  * `scan_report_target.json`

---

## 🎯 Learning Outcome

* Understood network scanning techniques
* Learned multi-threading for performance optimization
* Implemented service detection using banner grabbing
* Gained practical knowledge of basic vulnerability assessment

---

## 💡 Future Improvements

* GUI-based interface (Tkinter)
* Integration with real vulnerability databases (CVE)
* Export reports in PDF format
* Advanced service fingerprinting
