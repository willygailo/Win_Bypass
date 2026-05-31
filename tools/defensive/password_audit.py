# =============================================
# PASSWORD AUDIT TOOL
# Check password policy & strength
# For authorized pentesting only
# =============================================

import os
import subprocess
import re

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


def check_password_policy():
    """Check system password policy."""
    findings = {}
    output = run_cmd("net accounts")
    if output:
        for line in output.split("\n"):
            line = line.strip()
            if ":" in line:
                key, val = line.split(":", 1)
                findings[key.strip()] = val.strip()
    return findings


def check_account_lockout():
    """Check account lockout policy."""
    policy = {}
    output = run_cmd("net accounts")
    if output:
        for line in output.split("\n"):
            if "lockout" in line.lower():
                policy[line.strip()] = True
    return policy


def get_local_users():
    """Get local user accounts."""
    users = []
    output = run_cmd("net user")
    if output:
        in_list = False
        for line in output.split("\n"):
            if "User accounts" in line:
                in_list = True
                continue
            if in_list and line.strip() and "---" not in line:
                users.extend(line.split())
    return users


def check_password_age():
    """Check password age for users."""
    findings = []
    users = get_local_users()
    for user in users[:20]:
        output = run_cmd(f'net user "{user}" 2>nul')
        if output:
            for line in output.split("\n"):
                if "Password last set" in line:
                    findings.append({
                        "user": user,
                        "last_set": line.split(":", 1)[-1].strip()
                    })
                if "Password expires" in line:
                    findings.append({
                        "user": user,
                        "expires": line.split(":", 1)[-1].strip()
                    })
                if "Password changeable" in line:
                    findings.append({
                        "user": user,
                        "changeable": line.split(":", 1)[-1].strip()
                    })
    return findings


def check_shared_passwords():
    """Check for accounts sharing passwords (timing-based, simplified)."""
    findings = []
    users = get_local_users()
    if len(users) > 1:
        findings.append(f"Accounts found: {len(users)} — manual password audit recommended")
        for u in users[:10]:
            findings.append(f"  Account: {u}")
    return findings


def analyze_password_strength(password):
    """Analyze password strength."""
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Too short (min 8 chars)")

    if len(password) >= 12:
        score += 1
    if len(password) >= 16:
        score += 1

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("No lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("No uppercase letters")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("No digits")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("No special characters")

    if not re.search(r"(.)\1{2,}", password):
        score += 1
    else:
        feedback.append("Contains repeated characters")

    common = ["password", "123456", "qwerty", "admin", "letmein", "welcome"]
    if password.lower() not in common:
        score += 1
    else:
        feedback.append("Common password")

    levels = {
        range(0, 3): "WEAK",
        range(3, 5): "FAIR",
        range(5, 7): "GOOD",
        range(7, 10): "STRONG",
    }
    level = "UNKNOWN"
    for r, l in levels.items():
        if score in r:
            level = l
            break

    return {"score": score, "max": 9, "level": level, "feedback": feedback}


def check_brute_force_protection():
    """Check if account lockout is configured."""
    findings = []
    output = run_cmd("net accounts")
    if output:
        for line in output.split("\n"):
            if "lockout" in line.lower():
                findings.append(line.strip())
            if "Lockout" in line:
                findings.append(line.strip())
    return findings


def run_full_audit():
    logger = PentestLogger("password_audit")

    print("""
    ╔══════════════════════════════════════════╗
    ║     PASSWORD AUDIT TOOL                   ║
    ║     Policy & Strength Analysis            ║
    ╚══════════════════════════════════════════╝
    """)

    all_results = {}

    logger.info("Checking password policy...")
    policy = check_password_policy()
    for k, v in policy.items():
        logger.info(f"Policy: {k} = {v}")
    all_results["policy"] = policy

    logger.info("Getting local users...")
    users = get_local_users()
    logger.info(f"Users found: {len(users)}")
    all_results["users"] = users

    logger.info("Checking password age...")
    age = check_password_age()
    for a in age:
        if "last_set" in a:
            logger.info(f"User: {a['user']} | Last set: {a['last_set']}")
    all_results["password_age"] = age

    logger.info("Checking brute force protection...")
    lockout = check_brute_force_protection()
    for l in lockout:
        logger.info(f"Lockout: {l}")
    all_results["lockout"] = lockout

    # Password strength tester
    logger.info("\nPassword Strength Tester (interactive)")
    while True:
        pwd = input("  Enter password to test (or 'done'): ").strip()
        if pwd.lower() == "done":
            break
        result = analyze_password_strength(pwd)
        if result["level"] in ("WEAK", "FAIR"):
            logger.warning(f"Password: {result['level']} (Score: {result['score']}/{result['max']})")
        else:
            logger.success(f"Password: {result['level']} (Score: {result['score']}/{result['max']})")
        for f in result["feedback"]:
            logger.info(f"  - {f}")

    logger.save_report(all_results)
    return all_results


def interactive_mode():
    print("""
    ╔══════════════════════════════════════════╗
    ║     PASSWORD AUDIT TOOL                   ║
    ╚══════════════════════════════════════════╝
    """)

    print("  [1] Full password audit")
    print("  [2] Password policy only")
    print("  [3] Password strength tester")
    print("  [4] Account lockout check")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        run_full_audit()
    elif choice == "2":
        logger = PentestLogger("pwd_policy")
        policy = check_password_policy()
        for k, v in policy.items():
            logger.info(f"{k}: {v}")
        logger.save_report(policy)
    elif choice == "3":
        logger = PentestLogger("pwd_strength")
        print("  Enter passwords to test (type 'done' to finish):")
        while True:
            pwd = input("  Password: ").strip()
            if pwd.lower() == "done":
                break
            result = analyze_password_strength(pwd)
            logger.info(f"Score: {result['score']}/{result['max']} — {result['level']}")
            for f in result["feedback"]:
                logger.info(f"  {f}")
        logger.save_report()
    elif choice == "4":
        logger = PentestLogger("lockout_check")
        lockout = check_brute_force_protection()
        for l in lockout:
            logger.info(l)
        if not lockout:
            logger.warning("No lockout policy found")
        logger.save_report({"lockout": lockout})


if __name__ == "__main__":
    interactive_mode()
