# =============================================
# SYSTEM RECONNAISSANCE TOOL
# Windows enumeration for authorized pentests
# =============================================

import os
import sys
import subprocess
import platform
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from core.pentest_logger import PentestLogger


def run_cmd(cmd, timeout=30):
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=timeout
        )
        return result.stdout.strip()
    except Exception:
        return ""


def get_system_info():
    info = {}
    info["hostname"] = platform.node()
    info["os"] = platform.platform()
    info["architecture"] = platform.architecture()[0]
    info["processor"] = platform.processor()
    info["python"] = platform.python_version()

    info["computer_name"] = run_cmd("echo %COMPUTERNAME%")
    info["username"] = run_cmd("echo %USERNAME%")
    info["userdomain"] = run_cmd("echo %USERDOMAIN%")
    info["system_drive"] = run_cmd("echo %SYSTEMDRIVE%")
    info["windir"] = run_cmd("echo %WINDIR%")
    return info


def get_network_info():
    info = {}
    info["ipconfig"] = run_cmd("ipconfig /all")
    info["route"] = run_cmd("route print")
    info["arp"] = run_cmd("arp -a")
    info["dns"] = run_cmd("ipconfig /displaydns")
    info["connections"] = run_cmd("netstat -ano")
    return info


def get_users():
    output = run_cmd("net user")
    users = []
    if output:
        for line in output.split("\n"):
            line = line.strip()
            if line and not line.startswith("User accounts") and "---" not in line:
                users.extend(line.split())
    return users


def get_groups():
    output = run_cmd("net localgroup")
    groups = []
    if output:
        for line in output.split("\n"):
            line = line.strip()
            if line and not line.startswith("Aliases") and "---" not in line:
                groups.extend(line.split())
    return groups


def get_installed_software():
    software = []
    reg_paths = [
        r'HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\\*',
        r'HKLM\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\\*',
    ]
    for reg_path in reg_paths:
        output = run_cmd(f'reg query "{reg_path}" /v DisplayName 2>nul')
        if output:
            for line in output.split("\n"):
                if "DisplayName" in line:
                    parts = line.split()
                    if len(parts) >= 3:
                        software.append(" ".join(parts[2:]))
    return software


def get_services():
    output = run_cmd("tasklist /svc /fo csv")
    services = []
    if output:
        for line in output.split("\n")[1:]:
            if line.strip():
                services.append(line)
    return services[:50]


def get_processes():
    output = run_cmd("tasklist /fo csv")
    processes = []
    if output:
        for line in output.split("\n")[1:]:
            if line.strip():
                processes.append(line)
    return processes[:50]


def get_shares():
    output = run_cmd("net share")
    return output


def get_patches():
    output = run_cmd('wmic qfe get HotFixID,InstalledOn,Description 2>nul')
    return output


def get_drives():
    output = run_cmd("wmic logicaldisk get DeviceID,Size,FreeSpace,FileSystem,Description 2>nul")
    return output


def run_full_recon():
    logger = PentestLogger("system_recon")

    print("""
    ╔══════════════════════════════════════════╗
    ║     SYSTEM RECONNAISSANCE                 ║
    ║     Windows Enumeration Tool              ║
    ╚══════════════════════════════════════════╝
    """)

    logger.info("Gathering system information...")
    sys_info = get_system_info()
    for k, v in sys_info.items():
        logger.info(f"{k}: {v}")

    logger.info("Gathering network information...")
    net_info = get_network_info()

    logger.info("Enumerating users...")
    users = get_users()
    logger.info(f"Users found: {len(users)}")
    for u in users:
        logger.finding(f"User: {u}")

    logger.info("Enumerating groups...")
    groups = get_groups()
    logger.info(f"Groups found: {len(groups)}")
    for g in groups:
        logger.finding(f"Group: {g}")

    logger.info("Listing installed software...")
    software = get_installed_software()
    logger.info(f"Software entries: {len(software)}")

    logger.info("Listing services...")
    services = get_services()

    logger.info("Listing network shares...")
    shares = get_shares()
    if shares:
        logger.finding(f"Shares:\n{shares}")

    logger.info("Getting installed patches...")
    patches = get_patches()

    logger.info("Listing drives...")
    drives = get_drives()

    # Save full report
    report_data = {
        "system": sys_info,
        "users": users,
        "groups": groups,
        "software_count": len(software),
        "services_sample": services[:20],
        "shares": shares,
        "patches": patches,
        "drives": drives,
    }
    logger.save_report(report_data)

    print(f"\n  Recon complete. Check reports folder for full JSON report.")
    return report_data


def interactive_mode():
    print("""
    ╔══════════════════════════════════════════╗
    ║     SYSTEM RECONNAISSANCE                 ║
    ╚══════════════════════════════════════════╝
    """)

    print("  [1] Full system recon")
    print("  [2] Quick system info")
    print("  [3] Network info only")
    print("  [4] User enumeration only")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        run_full_recon()
    elif choice == "2":
        logger = PentestLogger("system_recon_quick")
        info = get_system_info()
        for k, v in info.items():
            logger.info(f"{k}: {v}")
        logger.save_report()
    elif choice == "3":
        logger = PentestLogger("network_info")
        info = get_network_info()
        for k, v in info.items():
            logger.info(f"--- {k} ---\n{v[:500]}")
        logger.save_report()
    elif choice == "4":
        logger = PentestLogger("user_enum")
        users = get_users()
        groups = get_groups()
        logger.info(f"Users: {users}")
        logger.info(f"Groups: {groups}")
        logger.save_report()


if __name__ == "__main__":
    interactive_mode()
