<div align="center">

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ██╗    ██╗██╗███╗   ██╗    ███████╗██╗   ██╗███████╗      ║
║   ██║    ██║██║████╗  ██║    ██╔════╝╚██╗ ██╔╝██╔════╝      ║
║   ██║ █╗ ██║██║██╔██╗ ██║    ███████╗ ╚████╔╝ █████╗        ║
║   ██║███╗██║██║██║╚██╗██║    ╚════██║  ╚██╔╝  ██╔══╝        ║
║   ╚███╔███╔╝██║██║ ╚████║    ███████║   ██║   ███████╗      ║
║    ╚══╝╚══╝ ╚═╝╚═╝  ╚═══╝    ╚══════╝   ╚═╝   ╚══════╝      ║
║                                                               ║
║            🛡️  PENTEST TOOLKIT v2.0  🛡️                     ║
║               Authorized Lab Testing Only                     ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

# 🐍 Win_Bypass v2.0

**Windows Pentest Toolkit** — All-in-one security testing suite para sa authorized engagements

[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Windows](https://img.shields.io/badge/Windows-10%2F11-0078D4?style=for-the-badge&logo=windows&logoColor=white)](https://microsoft.com)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](#)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)](#)

---

### ⚠️ AUTHORIZED TESTING ONLY

> 🚨 Ang mga tool na ito ay para sa **authorized penetration testing** at **educational lab environments** lamang.
> Huwag gamitin nang walang pahintulot — **BAWAL SA BATAS** ang unauthorized access.

---

## 📋 Overview

```
┌─────────────────────────────────────────────────────────────────┐
│  🎯  11 TOOLS    📁  3 CATEGORIES    📊  UNIFIED LOGGING      │
│  🔒  AES-256     🛡️  PBKDF2          📝  JSON REPORTS         │
└─────────────────────────────────────────────────────────────────┘
```

</div>

## 📁 Architecture

```
🪟 Win_Bypass/
│
├── 📂 core/
│   ├── __init__.py
│   └── 📝 pentest_logger.py              # Unified logging & reporting
│
├── 📂 tools/
│   ├── 📂 offensive/                      # ⚔️  Attack Tools
│   │   ├── __init__.py
│   │   ├── 🔐 pentest_file_encryptor.py   # AES-256 encryption/decryption
│   │   ├── 🦠 lab_ransomware_sim.py       # Ransomware simulator
│   │   ├── 🎭 authorized_se_framework.py  # Social engineering framework
│   │   └── 🛡️  Windows_Defender_bypass.py  # Defender status & bypass
│   │
│   ├── 📂 defensive/                      # 🛡️  Defense Tools
│   │   ├── __init__.py
│   │   ├── 🔑 access_protector.py         # Password-gated access
│   │   ├── ⬆️  priv_esc_checker.py         # Privilege escalation checker
│   │   ├── 🔍 persistence_checker.py      # Persistence detection
│   │   └── 🔏 password_audit.py           # Password policy audit
│   │
│   └── 📂 recon/                          # 🔍 Recon Tools
│       ├── __init__.py
│       ├── 🖥️  system_recon.py             # System enumeration
│       ├── 🕵️  credential_harvester.py     # Credential extraction
│       └── 🌐 network_scanner.py          # Port scanner
│
├── 📂 reports/                            # 📊 Auto-generated reports
│
├── 🚀 launcher.py                        # Python launcher (colored)
├── 🖱️  run_all.bat                        # Batch launcher (double-click)
└── 📖 readme.md
```

---

<div align="center">

## 🖥️ Supported OS

</div>

| OS | Status | Notes |
|:---|:------:|:------|
| 🪟 Windows 10 (build 19041+) | ✅ | Full support |
| 🪟 Windows 11 (all versions) | ✅ | Full support |
| 🪟 Windows 8.1 and below | ❌ | Not supported |
| 🐧 Linux / 🍎 macOS | ❌ | Not supported |

---

<div align="center">

## 📦 Prerequisites

</div>

| Requirement | Version | Install |
|:------------|:-------:|:--------|
| 🐍 Python | 3.8+ | [Download](https://python.org/downloads/) |
| 📦 pip | latest | Included with Python |
| 🪟 OS | Windows 10/11 | — |

### ⚡ Quick Setup

```bash
# Install all dependencies
pip install cryptography pyinstaller
```

---

<div align="center">

## 🚀 How to Run

</div>

### 🖱️ Option 1: Batch Launcher (Recommended)

```
Double-click run_all.bat → Pick tool → Done!
```

### 🐍 Option 2: Python Launcher

```
python launcher.py
```

✅ Colored output | ✅ Category grouping | ✅ Structure viewer | ✅ Report viewer

### ⌨️ Option 3: Direct Run

```bash
# ⚔️  Offensive
python tools/offensive/pentest_file_encryptor.py
python tools/offensive/lab_ransomware_sim.py
python tools/offensive/authorized_se_framework.py
python tools/offensive/Windows_Defender_bypass.py

# 🛡️  Defensive
python tools/defensive/access_protector.py
python tools/defensive/priv_esc_checker.py
python tools/defensive/persistence_checker.py
python tools/defensive/password_audit.py

# 🔍 Reconnaissance
python tools/recon/system_recon.py
python tools/recon/credential_harvester.py
python tools/recon/network_scanner.py
```

---

<div align="center">

## 🛠️ Tools

</div>

---

### ⚔️ OFFENSIVE TOOLS

<table>
<tr>
<td width="50%">

#### 🔐 `pentest_file_encryptor.py`

AES-256-CBC file encryption/decryption gamit ang PBKDF2 key derivation.

**Features:**
- ✅ Single file encrypt/decrypt
- ✅ Batch directory encrypt/decrypt
- ✅ AES-256-CBC with 480K PBKDF2 iterations
- ✅ File integrity verification (magic bytes)

**Dependencies:** `cryptography`

</td>
<td width="50%">

#### 🦠 `lab_ransomware_sim.py`

Ransomware simulation para sa lab environments.

**Features:**
- ✅ Encrypts all files in target directory
- ✅ Manifest file for tracking
- ✅ One-click decrypt with saved key
- ✅ Ransom note simulation

**Dependencies:** `cryptography`

</td>
</tr>
<tr>
<td>

#### 🎭 `authorized_se_framework.py`

Social engineering framework para sa phishing campaigns.

**Features:**
- ✅ 5 phishing email templates
- ✅ Landing page generator
- ✅ Full campaign export
- ✅ Template categorization

**Dependencies:** None (stdlib only)

</td>
<td>

#### 🛡️ `Windows_Defender_bypass.py`

Windows Defender status checker at bypass tool.

**Features:**
- ✅ Read-only status check (safe)
- ✅ Disable Defender (requires admin)
- ✅ AMSI bypass
- ✅ Exclusion management

**Dependencies:** None (stdlib only)

</td>
</tr>
</table>

---

### 🛡️ DEFENSIVE TOOLS

<table>
<tr>
<td width="50%">

#### 🔑 `access_protector.py`

Password-gated content access with brute force protection.

**Features:**
- ✅ PBKDF2-SHA256 (480K iterations)
- ✅ Account lockout (5 attempts)
- ✅ 5-minute lockout duration
- ✅ Audit logging

**Dependencies:** None (stdlib only)

</td>
<td width="50%">

#### ⬆️ `priv_esc_checker.py`

Check common Windows privilege escalation vectors.

**Features:**
- ✅ Unquoted service paths
- ✅ Autologon credentials check
- ✅ UAC configuration check
- ✅ Token privilege analysis

**Dependencies:** None (stdlib only)

</td>
</tr>
<tr>
<td>

#### 🔍 `persistence_checker.py`

Detect common persistence mechanisms on Windows.

**Features:**
- ✅ Scheduled tasks enumeration
- ✅ Startup folder monitoring
- ✅ Registry Run/RunOnce keys
- ✅ WMI event subscriptions

**Dependencies:** None (stdlib only)

</td>
<td>

#### 🔏 `password_audit.py`

Password policy checker at strength analyzer.

**Features:**
- ✅ Password policy review
- ✅ Account lockout policy
- ✅ Password age tracking
- ✅ Strength tester

**Dependencies:** None (stdlib only)

</td>
</tr>
</table>

---

### 🔍 RECONNAISSANCE TOOLS

<table>
<tr>
<td width="33%">

#### 🖥️ `system_recon.py`

Windows system enumeration for authorized pentests.

**Features:**
- ✅ System information
- ✅ Network configuration
- ✅ User/group enumeration
- ✅ Software listing

</td>
<td width="33%">

#### 🕵️ `credential_harvester.py`

Extract saved credentials for testing (lab only).

**Features:**
- ✅ WiFi passwords
- ✅ Saved RDP connections
- ✅ Browser data locations
- ✅ Environment secrets

</td>
<td width="33%">

#### 🌐 `network_scanner.py`

Port scanner at service detection tool.

**Features:**
- ✅ Host discovery (ping)
- ✅ Port scanning
- ✅ Banner grabbing
- ✅ Parallel threads

</td>
</tr>
</table>

---

<div align="center">

## 📊 Unified Logging

</div>

```
┌─────────────────────────────────────────────────────────────────┐
│  📝 All tools use core/pentest_logger.py for:                  │
│                                                                 │
│  🎨 Colored terminal output                                    │
│  📋 Session-based logging                                      │
│  📄 JSON report generation                                     │
│  🔍 Finding/warning/error classification                       │
│  📂 Auto-saved to reports/ folder                               │
└─────────────────────────────────────────────────────────────────┘
```

---

<div align="center">

## 🔨 Build as Executable

</div>

Gawing `.exe` para hindi na kailangan ng Python:

```bash
pip install pyinstaller

# ⚔️  Offensive
pyinstaller --onefile tools/offensive/pentest_file_encryptor.py
pyinstaller --onefile tools/offensive/lab_ransomware_sim.py
pyinstaller --onefile tools/offensive/authorized_se_framework.py
pyinstaller --onefile tools/offensive/Windows_Defender_bypass.py

# 🛡️  Defensive
pyinstaller --onefile tools/defensive/access_protector.py
pyinstaller --onefile tools/defensive/priv_esc_checker.py
pyinstaller --onefile tools/defensive/persistence_checker.py
pyinstaller --onefile tools/defensive/password_audit.py

# 🔍 Recon
pyinstaller --onefile tools/recon/system_recon.py
pyinstaller --onefile tools/recon/credential_harvester.py
pyinstaller --onefile tools/recon/network_scanner.py
```

---

<div align="center">

## 🐛 Troubleshooting

</div>

| 🔴 Problem | 🟢 Solusyon |
|:-----------|:------------|
| `ModuleNotFoundError: cryptography` | `pip install cryptography` |
| `PermissionError` sa Windows | Run as Administrator |
| `pyinstaller` not found | `pip install pyinstaller` |
| `Python is not recognized` | Add Python to PATH during install |
| Launcher says "not supported OS" | Windows 10 build 19041+ or Windows 11 lang |
| `Access denied` sa .bat file | Right-click > Run as administrator |
| Tools not showing in menu | Make sure all .py files are in correct folders |
| Reports not saving | Check write permissions on reports/ folder |

---

<div align="center">

## 🤝 Support

</div>

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   📧  Need help? Found a bug? Want to contribute?            ║
║                                                               ║
║   ┌─────────────────────────────────────────────────────┐    ║
║   │                                                     │    ║
║   │  🐛  Report Issues:                                 │    ║
║   │      → Open an issue on GitHub                      │    ║
║   │      → Include error logs from reports/ folder      │    ║
║   │      → Specify your Windows version                 │    ║
║   │                                                     │    ║
║   │  💡  Feature Requests:                               │    ║
║   │      → Open an issue with [FEATURE] tag             │    ║
║   │      → Describe the use case                        │    ║
║   │                                                     │    ║
║   │  🔧  Contributing:                                  │    ║
║   │      → Fork the repository                          │    ║
║   │      → Create a feature branch                      │    ║
║   │      → Submit a pull request                        │    ║
║   │                                                     │    ║
║   │  📧  Contact:                                       │    ║
║   │      → GitHub: @willygailo                          │    ║
║   │                                                     │    ║
║   └─────────────────────────────────────────────────────┘    ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

### 📊 Quick Stats

```
┌───────────────────────────────────────────────────────────────┐
│                                                               │
│   📁 Files:        20                                         │
│   🛠️  Tools:        11                                         │
│   📂 Categories:    3  (Offensive / Defensive / Recon)        │
│   📊 Reports:       Auto-generated in reports/                │
│   🐍 Python:        3.8+                                      │
│   🪟 Platform:      Windows 10/11 only                        │
│                                                               │
└───────────────────────────────────────────────────────────────┘
```

---

<div align="center">

## 📜 Disclaimer

</div>

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║  ⚠️  ANG MGA TOOL NA ITO AY GINAWA PARA SA:                 ║
║                                                               ║
║     ✅  Authorized security assessments                       ║
║     ✅  Educational lab environments                          ║
║     ✅  Penetration testing with written permission           ║
║                                                               ║
║  🚫  HINDI PARA SA:                                          ║
║                                                               ║
║     ❌  Unauthorized access                                   ║
║     ❌  Illegal activities                                    ║
║     ❌  Production systems without permission                 ║
║                                                               ║
║  📜  Ang creator ay hindi responsable sa anumang misuse.      ║
║      Siguraduhing may written permission bago gamitin.        ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

---

<div align="center">

**Made with 🐍 Python | 🛡️ For Security | 🎓 For Learning**

```
╔═══════════════════════════════════════════════════════════════╗
║                                                               ║
║   ⭐ Star this repo if you find it useful!                   ║
║                                                               ║
║   🐍 Win_Bypass v2.0 — Windows Pentest Toolkit               ║
║                                                               ║
╚═══════════════════════════════════════════════════════════════╝
```

</div>
