# Win_Bypass v2.0

Pentest toolkit para sa **authorized security testing** at **educational lab environments** lamang.

> **WARNING:** Ang mga tool na ito ay para sa **authorized penetration testing** at **educational lab environments** lamang. Huwag gamitin nang walang pahintulot — bawal sa batas ang unauthorized access.

---

## Architecture

```
Win_Bypass/
├── core/
│   ├── __init__.py
│   └── pentest_logger.py          # Unified logging & reporting
├── tools/
│   ├── __init__.py
│   ├── offensive/
│   │   ├── __init__.py
│   │   ├── pentest_file_encryptor.py   # AES-256 encryption/decryption
│   │   ├── lab_ransomware_sim.py       # Ransomware simulator
│   │   ├── authorized_se_framework.py  # Social engineering framework
│   │   └── Windows_Defender_bypass.py  # Defender status & bypass
│   ├── defensive/
│   │   ├── __init__.py
│   │   ├── access_protector.py         # Password-gated access
│   │   ├── priv_esc_checker.py         # Privilege escalation checker
│   │   ├── persistence_checker.py      # Persistence detection
│   │   └── password_audit.py           # Password policy audit
│   └── recon/
│       ├── __init__.py
│       ├── system_recon.py             # System enumeration
│       ├── credential_harvester.py     # Credential extraction
│       └── network_scanner.py          # Port scanner
├── reports/                         # Auto-generated reports
├── launcher.py                      # Python launcher (colored)
├── run_all.bat                      # Batch launcher (double-click)
└── readme.md
```

---

## Supported OS

| OS | Support |
|----|---------|
| Windows 10 (build 19041+) | Supported |
| Windows 11 (all versions) | Supported |
| Windows 8.1 and below | **Not supported** |
| Linux / macOS | **Not supported** |

---

## Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.8+ |
| pip | latest |
| OS | Windows 10/11 only |

### Quick Setup

```bash
pip install cryptography pyinstaller
```

---

## How to Run

### Option 1: Batch Launcher (Recommended)

Doble-click lang ang `run_all.bat` — may menu na magpipick ng tool.

### Option 2: Python Launcher

Mas detailed — may colored output, category grouping, at project structure viewer.

```bash
python launcher.py
```

### Option 3: Direct Run

```bash
python tools/offensive/pentest_file_encryptor.py
python tools/defensive/access_protector.py
python tools/offensive/lab_ransomware_sim.py
python tools/offensive/authorized_se_framework.py
python tools/offensive/Windows_Defender_bypass.py
python tools/recon/system_recon.py
python tools/defensive/priv_esc_checker.py
python tools/recon/credential_harvester.py
python tools/recon/network_scanner.py
python tools/defensive/persistence_checker.py
python tools/defensive/password_audit.py
```

---

## Tools

### OFFENSIVE

#### `pentest_file_encryptor.py`

AES-256-CBC file encryption/decryption gamit ang PBKDF2 key derivation. May batch encrypt/decrypt support.

**Features:**
- Single file encrypt/decrypt
- Batch directory encrypt/decrypt
- AES-256-CBC with 480K PBKDF2 iterations
- File integrity verification (magic bytes)

**Dependencies:** `cryptography`

---

#### `lab_ransomware_sim.py`

Ransomware simulation para sa lab environments. Practice incident response at decryption workflow.

**Features:**
- Encrypts all files in target directory
- Manifest file for tracking encrypted files
- One-click decrypt with saved key
- Ransom note simulation

**Dependencies:** `cryptography`

---

#### `authorized_se_framework.py`

Social engineering framework para sa phishing campaigns at SE assessments.

**Features:**
- 5 pre-built phishing email templates (password expiry, IT helpdesk, invoice, HR policy, security alert)
- Landing page generator (credential harvesting form)
- Full campaign export (JSON + HTML + email files)
- Template categorization

**Dependencies:** None (stdlib only)

---

#### `Windows_Defender_bypass.py`

Windows Defender status checker at bypass tool.

**Features:**
- Read-only status check (safe)
- Disable Defender components (requires admin)
- AMSI bypass
- Exclusion management
- Service control

**Dependencies:** None (stdlib only)

---

### DEFENSIVE

#### `access_protector.py`

Password-gated content access with brute force protection.

**Features:**
- PBKDF2-SHA256 password hashing (480K iterations)
- Account lockout after 5 failed attempts
- 5-minute lockout duration
- Audit logging

**Dependencies:** None (stdlib only)

---

#### `priv_esc_checker.py`

Check common Windows privilege escalation vectors.

**Features:**
- Unquoted service paths
- Autologon credentials check
- UAC configuration check
- Token privilege analysis
- Password policy review
- Startup items enumeration
- Weak file permissions check
- Scheduled tasks review

**Dependencies:** None (stdlib only)

---

#### `persistence_checker.py`

Detect common persistence mechanisms on Windows.

**Features:**
- Scheduled tasks enumeration
- Startup folder monitoring
- Registry Run/RunOnce keys
- WMI event subscriptions
- Browser extension check
- Hosts file analysis
- Services review

**Dependencies:** None (stdlib only)

---

#### `password_audit.py`

Password policy checker at strength analyzer.

**Features:**
- System password policy review
- Account lockout policy check
- Password age tracking
- Interactive password strength tester
- Local user enumeration

**Dependencies:** None (stdlib only)

---

### RECONNAISSANCE

#### `system_recon.py`

Windows system enumeration for authorized pentests.

**Features:**
- System information gathering
- Network configuration
- User/group enumeration
- Installed software listing
- Service/process listing
- Network shares
- Installed patches
- Drive information

**Dependencies:** None (stdlib only)

---

#### `credential_harvester.py`

Extract saved credentials for testing (lab only).

**Features:**
- WiFi password extraction
- Saved RDP connections
- Browser data location detection
- Environment variable secrets
- Saved Windows credentials (names only)

**Dependencies:** None (stdlib only)

---

#### `network_scanner.py`

Port scanner at service detection tool.

**Features:**
- Network host discovery (ping sweep)
- Port scanning (common ports)
- Service banner grabbing
- Parallel thread scanning
- ARP table viewing
- Custom port range support

**Dependencies:** None (stdlib only)

---

## Unified Logging

Lahat ng tools ay may **core/pentest_logger.py** module na nagpo-provide ng:

- Colored terminal output
- Session-based logging
- JSON report generation
- Finding/warning/error classification
- Report history sa `reports/` folder

Reports ay auto-saved sa `reports/` folder as both `.log` at `.json` files.

---

## Build as Executable

Gawing `.exe` para hindi na kailangan ng Python:

```bash
pip install pyinstaller

pyinstaller --onefile tools/offensive/pentest_file_encryptor.py
pyinstaller --onefile tools/defensive/access_protector.py
pyinstaller --onefile tools/offensive/lab_ransomware_sim.py
pyinstaller --onefile tools/offensive/authorized_se_framework.py
pyinstaller --onefile tools/offensive/Windows_Defender_bypass.py
pyinstaller --onefile tools/recon/system_recon.py
pyinstaller --onefile tools/defensive/priv_esc_checker.py
pyinstaller --onefile tools/recon/credential_harvester.py
pyinstaller --onefile tools/recon/network_scanner.py
pyinstaller --onefile tools/defensive/persistence_checker.py
pyinstaller --onefile tools/defensive/password_audit.py
```

---

## Troubleshooting

| Problem | Solusyon |
|---------|----------|
| `ModuleNotFoundError: cryptography` | `pip install cryptography` |
| `PermissionError` sa Windows | Run as Administrator |
| `pyinstaller` not found | `pip install pyinstaller` |
| `Python is not recognized` | Add Python to PATH during install |
| Launcher says "not supported OS" | Windows 10 build 19041+ or Windows 11 lang |
| `Access denied` sa .bat file | Right-click > Run as administrator |
| Tools not showing in menu | Make sure all .py files are in correct folders |
| Reports not saving | Check write permissions on reports/ folder |

---

## Disclaimer

Ang mga tool na ito ay ginawa para sa **authorized security assessments** at **educational lab environments** lamang. Ang creator ay hindi responsable sa anumang misuse. Siguraduhing may written permission bago gamitin sa production systems.
