# ⚡ CyberSpeed: Next-Gen Internet Speed Tester
<img width="1902" height="984" alt="Screenshot 2026-05-07 005144" src="https://github.com/user-attachments/assets/eac537bd-e34e-4ee5-bfa1-9752a29044b2" />

![Cyberpunk Aesthetic](https://img.shields.io/badge/Aesthetic-Cyberpunk-ff00ff?style=for-the-badge)
![Python Version](https://img.shields.io/badge/Python-3.12-00f2ff?style=for-the-badge&logo=python)
![GUI Framework](https://img.shields.io/badge/UI-CustomTkinter-blueviolet?style=for-the-badge)

**CyberSpeed** is a premium, professional-grade desktop application designed to measure your internet performance with a stunning cyberpunk aesthetic. Built using Python, it combines accuracy with high-end visual design, featuring live animations, real-time graphing, and detailed network reporting.

---

## ✨ Key Features

- 🚀 **Futuristic UI**: A sleek, dark-mode interface with neon cyan and magenta accents.
- 📊 **Live Speed Graph**: Real-time visualization of data fluctuations using Matplotlib.
- ⚡ **Multi-Threaded**: Perform tests without the GUI freezing or lagging.
- 🌐 **Network Intelligence**: Automatically detects your ISP, IP Address, and server location.
- 📥 **Detailed Metrics**: Measures Download, Upload, and Ping (Latency) with high precision.
- 📄 **Pro Export**: Export your results into professionally formatted **PDF** or **TXT** reports.
- 🕰️ **History Tracking**: Automatically saves your last 50 test results locally.
- 🌊 **Smooth Animations**: Features an attractive splash screen and animated progress bars.

---

## 🛠️ Technology Stack

| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.12 |
| **UI Framework** | CustomTkinter |
| **Graphing** | Matplotlib |
| **Speed Logic** | speedtest-cli |
| **Exporting** | FPDF2 |
| **Networking** | requests, socket |

---

## 🚀 Getting Started

### Prerequisites
Ensure you have Python 3.12+ installed on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/ADARSH685-BOT/Internet-Speed-Test-Desktop-Application.git
cd Internet-Speed-Test-Desktop-Application
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Application
```bash
python main.py
```

---

## 📦 Creating an Executable (.exe)

Want to run it as a standalone app? Use PyInstaller:

```bash
pip install pyinstaller
pyinstaller --noconsole --onefile --name "CyberSpeed" --add-data "utils.py;." --add-data "ui.py;." --add-data "speed_test.py;." main.py
```

---

## 🎨 Design Philosophy

CyberSpeed was designed to move away from boring, utility-style applications. It embraces the **Cyberpunk 2077** and **Synthwave** aesthetics:
- **Primary Colors**: `#00f2ff` (Neon Cyan) and `#ff00ff` (Neon Magenta).
- **Typography**: Uses high-tech, geometric typefaces for an "orbital" feel.
- **Glassmorphism**: Subtle card borders and dark backgrounds for depth.

---

## 📝 Future Roadmap
- [ ] Add manual server selection.
- [ ] Implement a system tray minimization feature.
- [ ] Add world-map visualization for server locations.
- [ ] Multi-language support.

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the [issues page](https://github.com/ADARSH685-BOT/Internet-Speed-Test-Desktop-Application/issues).

---

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.

---

<p align="center">
  Developed with ❤️ by <a href="https://github.com/ADARSH685-BOT">Adarsh Kumar</a>
</p>
