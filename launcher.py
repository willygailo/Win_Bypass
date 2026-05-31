"""
Win_Bypass Launcher v2.0
Only supports Windows 10/11 (Pro and Non-Pro)
All tools for authorized pentesting only
"""

import sys
import os
import platform
import subprocess
import ctypes

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SUPPORTED_BUILD_MIN = 19041

ALL_TOOLS = [
    ("1", "tools/offensive/pentest_file_encryptor.py", "File encryption/decryption", "cryptography"),
    ("2", "tools/defensive/access_protector.py", "Password-gated access control", None),
    ("3", "tools/offensive/lab_ransomware_sim.py", "Ransomware simulator (lab)", "cryptography"),
    ("4", "tools/offensive/authorized_se_framework.py", "Social engineering framework", None),
    ("5", "tools/offensive/Windows_Defender_bypass.py", "Defender status & bypass", None),
    ("6", "tools/recon/system_recon.py", "System reconnaissance", None),
    ("7", "tools/defensive/priv_esc_checker.py", "Privilege escalation checker", None),
    ("8", "tools/recon/credential_harvester.py", "Credential harvester (lab)", None),
    ("9", "tools/recon/network_scanner.py", "Port scanner & service detection", None),
    ("10", "tools/defensive/persistence_checker.py", "Persistence mechanism checker", None),
    ("11", "tools/defensive/password_audit.py", "Password policy & strength audit", None),
]


class Colors:
    RESET = "\033[0m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def cprint(text, color=Colors.RESET):
    print(f"{color}{text}{Colors.RESET}")


def check_windows_version():
    if os.name != "nt":
        return False, "Not Windows"
    ver = sys.getwindowsversion()
    build = ver.build
    if build < SUPPORTED_BUILD_MIN:
        return False, f"Windows {ver.major}.{ver.minor} build {build} (too old)"
    os_name = "Windows 11" if build >= 22000 else "Windows 10"
    return True, f"{os_name} (build {build})"


def check_python():
    ver = sys.version_info
    if ver < (3, 8):
        return False, f"Python {ver.major}.{ver.minor} (need 3.8+)"
    return True, f"Python {ver.major}.{ver.minor}.{ver.micro}"


def check_dependency(package):
    try:
        __import__(package)
        return True
    except ImportError:
        return False


def run_script(script_name):
    path = os.path.join(BASE_DIR, script_name)
    if not os.path.exists(path):
        cprint(f"  [!] File not found: {script_name}", Colors.RED)
        return

    cprint(f"\n{'='*50}", Colors.CYAN)
    cprint(f"  Running: {os.path.basename(script_name)}", Colors.CYAN)
    cprint(f"{'='*50}\n", Colors.CYAN)

    subprocess.run(
        [sys.executable, path],
        cwd=BASE_DIR,
    )


def banner():
    clear_screen()
    cprint("""
    ╔══════════════════════════════════════════════════╗
    ║         WIN_BYPASS - PENTEST TOOLKIT v2.0        ║
    ║         Authorized Lab Testing Only               ║
    ╚══════════════════════════════════════════════════╝
    """, Colors.BOLD + Colors.CYAN)


def show_structure():
    cprint("\n  Project Structure:", Colors.CYAN)
    cprint("  ==================", Colors.CYAN)
    structure = """
  Win_Bypass/
  ├── core/
  │   └── pentest_logger.py      # Unified logging
  ├── tools/
  │   ├── offensive/
  │   │   ├── file_encryptor.py
  │   │   ├── ransomware_sim.py
  │   │   ├── se_framework.py
  │   │   └── defender_bypass.py
  │   ├── defensive/
  │   │   ├── access_protector.py
  │   │   ├── priv_esc_checker.py
  │   │   ├── persistence_checker.py
  │   │   └── password_audit.py
  │   └── recon/
  │       ├── system_recon.py
  │       ├── credential_harvester.py
  │       └── network_scanner.py
  ├── reports/                     # Auto-generated
  ├── launcher.py
  └── run_all.bat
    """
    cprint(structure, Colors.RESET)


def main():
    banner()

    win_ok, win_msg = check_windows_version()
    if win_ok:
        cprint(f"  [OK] {win_msg}", Colors.GREEN)
    else:
        cprint(f"  [X]  {win_msg}", Colors.RED)
        cprint(f"  [X]  This toolkit only supports Windows 10/11", Colors.RED)
        input("\n  Press Enter to exit...")
        sys.exit(1)

    py_ok, py_msg = check_python()
    if py_ok:
        cprint(f"  [OK] {py_msg}", Colors.GREEN)
    else:
        cprint(f"  [X]  {py_msg}", Colors.RED)
        input("\n  Press Enter to exit...")
        sys.exit(1)

    deps = {
        "cryptography": "file_encryptor, ransomware_sim"
    }
    missing = []
    for pkg, used_by in deps.items():
        if check_dependency(pkg):
            cprint(f"  [OK] {pkg}", Colors.GREEN)
        else:
            cprint(f"  [!] {pkg} (needed by: {used_by})", Colors.YELLOW)
            missing.append(pkg)

    if missing:
        cprint(f"\n  Install missing deps: pip install {' '.join(missing)}", Colors.YELLOW)
        ans = input("  Install now? (y/n): ").strip().lower()
        if ans == "y":
            subprocess.run([sys.executable, "-m", "pip", "install"] + missing)
            cprint("  [OK] Dependencies installed.", Colors.GREEN)

    categories = {
        "OFFENSIVE": ["1", "3", "4", "5", "8"],
        "DEFENSIVE": ["2", "7", "10", "11"],
        "RECONNAISSANCE": ["6", "9"],
    }

    while True:
        cprint(f"\n  {'='*48}", Colors.CYAN)
        cprint("  Available Tools:", Colors.BOLD)
        cprint(f"  {'='*48}", Colors.CYAN)

        for cat, tool_ids in categories.items():
            cprint(f"\n  --- {cat} ---", Colors.MAGENTA)
            for num, name, desc, _ in ALL_TOOLS:
                if num in tool_ids:
                    cprint(f"  [{num:>2}] {os.path.basename(name)}", Colors.GREEN)
                    cprint(f"       {desc}", Colors.RESET)

        cprint(f"\n  {'='*48}", Colors.CYAN)
        cprint(f"  [A]  Run All Tools", Colors.YELLOW)
        cprint(f"  [S]  Show Project Structure", Colors.YELLOW)
        cprint(f"  [R]  View Reports", Colors.YELLOW)
        cprint(f"  [0]  Exit", Colors.YELLOW)
        cprint(f"  {'='*48}", Colors.CYAN)

        choice = input("\n  Select: ").strip().lower()

        if choice == "0":
            cprint("\n  Goodbye!", Colors.GREEN)
            break
        elif choice == "a":
            for num, name, desc, _ in ALL_TOOLS:
                run_script(name)
            cprint("\n  All tools executed.", Colors.GREEN)
            input("  Press Enter...")
        elif choice == "s":
            show_structure()
            input("\n  Press Enter...")
        elif choice == "r":
            reports_dir = os.path.join(BASE_DIR, "reports")
            if os.path.exists(reports_dir):
                files = os.listdir(reports_dir)
                cprint(f"\n  Reports ({len(files)} files):", Colors.CYAN)
                for f in sorted(files)[-20:]:
                    cprint(f"    {f}", Colors.RESET)
            else:
                cprint("  No reports yet.", Colors.YELLOW)
            input("\n  Press Enter...")
        elif choice in [t[0] for t in ALL_TOOLS]:
            selected = next(t for t in ALL_TOOLS if t[0] == choice)
            run_script(selected[1])
            input("\n  Press Enter to continue...")
        else:
            cprint("  [!] Invalid choice", Colors.RED)
            input("  Press Enter to continue...")

        banner()
        cprint(f"  [OK] {win_msg}", Colors.GREEN)
        cprint(f"  [OK] {py_msg}", Colors.GREEN)


if __name__ == "__main__":
    main()
