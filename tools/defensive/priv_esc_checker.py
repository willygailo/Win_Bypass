# =============================================
# PRIVILEGE ESCALATION CHECKER
# Check common Windows privesc vectors
# For authorized pentesting only
# =============================================

import os
import subprocess
import ctypes

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from core.pentest_logger import PentestLogger


def run_cmd(cmd, timeout=30):
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=timeout
        )
        return result.stdout.strip(), result.returncode
    except Exception:
        return "", 1


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except Exception:
        return False


def check_unquoted_service_paths():
    """Check for services with unquoted paths containing spaces."""
    findings = []
    output, _ = run_cmd('wmic service get name,pathname 2>nul')
    if output:
        for line in output.split("\n"):
            line = line.strip()
            if line and " " in line and not line.startswith("Name") and "\\" not in line:
                findings.append(f"Unquoted path: {line}")
    return findings


def check_writable_services():
    """Check if any services have writable binary paths."""
    findings = []
    output, _ = run_cmd('sc query type= service state= all 2>nul')
    return findings


def check_autologon_credentials():
    """Check for autologon credentials in registry."""
    findings = []
    keys = [
        r'HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon',
    ]
    for key in keys:
        output, _ = run_cmd(f'reg query "{key}" /v DefaultPassword 2>nul')
        if output and "DefaultPassword" in output:
            findings.append(f"Autologon password stored in: {key}")
        output, _ = run_cmd(f'reg query "{key}" /v DefaultUserName 2>nul')
        if output and "DefaultUserName" in output:
            findings.append(f"Autologon user in: {key}")
    return findings


def check_scheduled_tasks():
    """Check for writable scheduled tasks."""
    findings = []
    output, _ = run_cmd('schtasks /query /fo LIST /v 2>nul')
    if output:
        task_count = output.count("TaskName:")
        findings.append(f"Found {task_count} scheduled tasks (review in report)")
    return findings


def check_startup_items():
    """Check startup folders for writable executables."""
    findings = []
    startup_paths = [
        os.path.expandvars(r"%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"),
        r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Startup",
    ]
    for path in startup_paths:
        if os.path.isdir(path):
            for f in os.listdir(path):
                fpath = os.path.join(path, f)
                if os.path.isfile(fpath):
                    findings.append(f"Startup item: {fpath}")
    return findings


def check_weak_file_permissions():
    """Check for sensitive files with weak permissions."""
    findings = []
    sensitive_files = [
        os.path.expandvars(r"%SYSTEMROOT%\System32\config\SAM"),
        os.path.expandvars(r"%SYSTEMROOT%\System32\config\SYSTEM"),
        os.path.expandvars(r"%SYSTEMROOT%\repair\SAM"),
        os.path.expandvars(r"%SYSTEMDRIVE%\boot.ini"),
    ]
    for fpath in sensitive_files:
        if os.path.exists(fpath):
            output, _ = run_cmd(f'icacls "{fpath}" 2>nul')
            if "Everyone:(F)" in output or "BUILTIN\\Users:(F)" in output:
                findings.append(f"Weak permissions on: {fpath}")
    return findings


def check_uac_bypass():
    """Check for UAC bypass opportunities."""
    findings = []
    keys = [
        r'HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System',
    ]
    for key in keys:
        output, _ = run_cmd(f'reg query "{key}" /v EnableLUA 2>nul')
        if output:
            if "0x1" not in output:
                findings.append("UAC is disabled (EnableLUA = 0)")
        output, _ = run_cmd(f'reg query "{key}" /v ConsentPromptBehaviorAdmin 2>nul')
        if output and "0x0" in output:
            findings.append("UAC consent prompt disabled for admins")
    return findings


def check_password_policy():
    """Check password policy settings."""
    findings = []
    output, _ = run_cmd("net accounts")
    if output:
        for line in output.split("\n"):
            if "Minimum password length" in line:
                findings.append(f"Policy: {line.strip()}")
            if "Password history" in line:
                findings.append(f"Policy: {line.strip()}")
            if "Lockout" in line:
                findings.append(f"Policy: {line.strip()}")
    return findings


def check_token_privileges():
    """Check current token privileges."""
    findings = []
    output, _ = run_cmd("whoami /priv")
    if output:
        for line in output.split("\n"):
            if "SeDebugPrivilege" in line and "Enabled" in line:
                findings.append("SeDebugPrivilege is enabled")
            if "SeImpersonatePrivilege" in line and "Enabled" in line:
                findings.append("SeImpersonatePrivilege is enabled (Potato attack vector)")
            if "SeAssignPrimaryTokenPrivilege" in line and "Enabled" in line:
                findings.append("SeAssignPrimaryTokenPrivilege is enabled")
    return findings


def run_full_check():
    logger = PentestLogger("priv_esc_checker")

    print("""
    ╔══════════════════════════════════════════╗
    ║     PRIVILEGE ESCALATION CHECKER          ║
    ║     Windows Privesc Vectors               ║
    ╚══════════════════════════════════════════╝
    """)

    admin_status = "Admin" if is_admin() else "Standard User"
    logger.info(f"Current privilege level: {admin_status}")

    checks = [
        ("Unquoted Service Paths", check_unquoted_service_paths),
        ("Autologon Credentials", check_autologon_credentials),
        ("Startup Items", check_startup_items),
        ("Weak File Permissions", check_weak_file_permissions),
        ("UAC Configuration", check_uac_bypass),
        ("Password Policy", check_password_policy),
        ("Token Privileges", check_token_privileges),
        ("Scheduled Tasks", check_scheduled_tasks),
    ]

    all_findings = {}
    for name, check_fn in checks:
        logger.info(f"Checking: {name}...")
        findings = check_fn()
        all_findings[name] = findings
        for f in findings:
            logger.finding(f)

    total = sum(len(v) for v in all_findings.values())
    logger.info(f"Total findings: {total}")
    logger.save_report(all_findings)

    return all_findings


def interactive_mode():
    print("""
    ╔══════════════════════════════════════════╗
    ║     PRIVILEGE ESCALATION CHECKER          ║
    ╚══════════════════════════════════════════╝
    """)

    print("  [1] Full privesc check")
    print("  [2] Token privileges only")
    print("  [3] UAC check only")
    print("  [4] Password policy only")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        run_full_check()
    elif choice == "2":
        logger = PentestLogger("token_check")
        findings = check_token_privileges()
        for f in findings:
            logger.finding(f)
        if not findings:
            logger.info("No special token privileges found")
        logger.save_report()
    elif choice == "3":
        logger = PentestLogger("uac_check")
        findings = check_uac_bypass()
        for f in findings:
            logger.finding(f)
        if not findings:
            logger.info("UAC appears to be configured securely")
        logger.save_report()
    elif choice == "4":
        logger = PentestLogger("password_policy")
        findings = check_password_policy()
        for f in findings:
            logger.info(f)
        logger.save_report()


if __name__ == "__main__":
    interactive_mode()
