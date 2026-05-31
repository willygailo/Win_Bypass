# =============================================
# PERSISTENCE CHECKER
# Detect common persistence mechanisms
# For authorized pentesting only
# =============================================

import os
import subprocess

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


def check_scheduled_tasks():
    """Enumerate scheduled tasks."""
    findings = []
    output = run_cmd('schtasks /query /fo LIST /v 2>nul')
    if output:
        current_task = {}
        for line in output.split("\n"):
            line = line.strip()
            if line.startswith("TaskName:"):
                if current_task:
                    findings.append(current_task)
                current_task = {"name": line.split(":", 1)[-1].strip()}
            elif line.startswith("Task To Run:"):
                current_task["command"] = line.split(":", 1)[-1].strip()
            elif line.startswith("Run As User:"):
                current_task["user"] = line.split(":", 1)[-1].strip()
            elif line.startswith("Schedule Type:"):
                current_task["schedule"] = line.split(":", 1)[-1].strip()
        if current_task:
            findings.append(current_task)
    return findings


def check_startup_items():
    """Check startup folders and registry."""
    findings = []
    startup_paths = [
        (os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"), "User Startup"),
        (r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Startup", "All Users Startup"),
    ]
    for path, label in startup_paths:
        if os.path.isdir(path):
            for f in os.listdir(path):
                fpath = os.path.join(path, f)
                if os.path.isfile(fpath):
                    findings.append({"location": label, "file": f, "path": fpath})

    reg_keys = [
        (r'HKCU\Software\Microsoft\Windows\CurrentVersion\Run', "User Run"),
        (r'HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce', "User RunOnce"),
        (r'HKLM\Software\Microsoft\Windows\CurrentVersion\Run', "Machine Run"),
        (r'HKLM\Software\Microsoft\Windows\CurrentVersion\RunOnce', "Machine RunOnce"),
        (r'HKLM\Software\Microsoft\Windows\CurrentVersion\RunServices', "RunServices"),
        (r'HKLM\Software\Microsoft\Windows\CurrentVersion\RunServicesOnce', "RunServicesOnce"),
    ]
    for key, label in reg_keys:
        output = run_cmd(f'reg query "{key}" 2>nul')
        if output:
            for line in output.split("\n"):
                if "REG_" in line:
                    findings.append({"location": label, "entry": line.strip()})

    return findings


def check_services():
    """Check for suspicious services."""
    findings = []
    output = run_cmd('wmic service get Name,DisplayName,PathName,StartMode 2>nul')
    if output:
        for line in output.split("\n"):
            line = line.strip()
            if line and not line.startswith("Name") and "  " in line:
                parts = line.split("  ")
                if len(parts) >= 2:
                    findings.append({"service": line[:100]})
    return findings


def check_wmi_subscriptions():
    """Check for WMI event subscriptions."""
    findings = []
    output = run_cmd(
        'powershell -Command "Get-WMIObject -Namespace root\\Subscription -Class __EventFilter | Select Name,Query" 2>nul'
    )
    if output and "Name" not in output[:20]:
        for line in output.split("\n"):
            if line.strip():
                findings.append({"wmi_filter": line.strip()})

    output = run_cmd(
        'powershell -Command "Get-WMIObject -Namespace root\\Subscription -Class __EventConsumer | Select Name,CommandLineTemplate" 2>nul'
    )
    if output and "Name" not in output[:20]:
        for line in output.split("\n"):
            if line.strip():
                findings.append({"wmi_consumer": line.strip()})
    return findings


def check_browser_extensions():
    """Check for suspicious browser extensions."""
    findings = []
    chrome_ext = os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data\Default\Extensions")
    if os.path.exists(chrome_ext):
        for ext_id in os.listdir(chrome_ext):
            ext_path = os.path.join(chrome_ext, ext_id)
            if os.path.isdir(ext_path):
                manifest = os.path.join(ext_path, os.listdir(ext_path)[0], "manifest.json") if os.listdir(ext_path) else None
                if manifest and os.path.exists(manifest):
                    findings.append({"browser": "Chrome", "ext_id": ext_id})
    return findings


def check_hosts_file():
    """Check hosts file for modifications."""
    findings = []
    hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
    if os.path.exists(hosts_path):
        with open(hosts_path, "r") as f:
            lines = f.readlines()
        custom = [l.strip() for l in lines if l.strip() and not l.startswith("#")]
        if custom:
            findings.append({"hosts_entries": custom})
    return findings


def check_dns_cache():
    """Check DNS cache for suspicious entries."""
    findings = []
    output = run_cmd("ipconfig /displaydns")
    if output:
        entry_count = output.count("Record Name")
        findings.append({"dns_cache_entries": entry_count})
    return findings


def run_full_check():
    logger = PentestLogger("persistence_checker")

    print("""
    ╔══════════════════════════════════════════╗
    ║     PERSISTENCE CHECKER                   ║
    ║     Detect Persistence Mechanisms         ║
    ╚══════════════════════════════════════════╝
    """)

    all_results = {}

    logger.info("Checking scheduled tasks...")
    tasks = check_scheduled_tasks()
    logger.info(f"Found {len(tasks)} scheduled tasks")
    all_results["scheduled_tasks"] = tasks

    logger.info("Checking startup items...")
    startup = check_startup_items()
    for s in startup:
        logger.finding(f"Startup: {s.get('location', '')} - {s.get('file', s.get('entry', ''))}")
    all_results["startup_items"] = startup

    logger.info("Checking services...")
    services = check_services()
    logger.info(f"Found {len(services)} services")
    all_results["services"] = services

    logger.info("Checking WMI subscriptions...")
    wmi = check_wmi_subscriptions()
    for w in wmi:
        logger.finding(f"WMI: {w}")
    all_results["wmi"] = wmi

    logger.info("Checking hosts file...")
    hosts = check_hosts_file()
    for h in hosts:
        logger.finding(f"Hosts: {h}")
    all_results["hosts_file"] = hosts

    logger.info("Checking browser extensions...")
    extensions = check_browser_extensions()
    logger.info(f"Found {len(extensions)} extensions")
    all_results["extensions"] = extensions

    logger.save_report(all_results)
    return all_results


def interactive_mode():
    print("""
    ╔══════════════════════════════════════════╗
    ║     PERSISTENCE CHECKER                   ║
    ╚══════════════════════════════════════════╝
    """)

    print("  [1] Full persistence check")
    print("  [2] Scheduled tasks only")
    print("  [3] Startup items only")
    print("  [4] Services only")
    print("  [5] Hosts file check")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        run_full_check()
    elif choice == "2":
        logger = PentestLogger("sched_tasks")
        tasks = check_scheduled_tasks()
        for t in tasks:
            logger.info(f"Task: {t.get('name', 'N/A')} | Run: {t.get('command', 'N/A')}")
        logger.save_report({"tasks": tasks})
    elif choice == "3":
        logger = PentestLogger("startup_check")
        items = check_startup_items()
        for i in items:
            logger.finding(f"{i.get('location', '')}: {i.get('file', i.get('entry', ''))}")
        logger.save_report({"startup": items})
    elif choice == "4":
        logger = PentestLogger("service_check")
        services = check_services()
        for s in services:
            logger.info(f"Service: {s}")
        logger.save_report({"services": services})
    elif choice == "5":
        logger = PentestLogger("hosts_check")
        hosts = check_hosts_file()
        for h in hosts:
            logger.finding(f"Hosts: {h}")
        logger.save_report({"hosts": hosts})


if __name__ == "__main__":
    interactive_mode()
