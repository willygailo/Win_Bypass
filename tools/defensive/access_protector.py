# =============================================
# ACCESS CONTROL PROTECTOR
# Password-gated content access with lockout
# =============================================

import os
import sys
import hashlib
import json
import time
import secrets

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from core.pentest_logger import PentestLogger

LOCKOUT_FILE = "access_lockout.json"
MAX_ATTEMPTS = 5
LOCKOUT_SECONDS = 300


def load_lockout():
    if os.path.exists(LOCKOUT_FILE):
        with open(LOCKOUT_FILE, "r") as f:
            return json.load(f)
    return {"attempts": 0, "locked_until": 0}


def save_lockout(data):
    with open(LOCKOUT_FILE, "w") as f:
        json.dump(data, f)


def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 480000)
    return f"{salt}:{hashed.hex()}"


def verify_password(password, stored_hash):
    salt, hash_hex = stored_hash.split(":")
    hashed = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 480000)
    return secrets.compare_digest(hashed.hex(), hash_hex)


def check_access():
    logger = PentestLogger("access_protector")

    print("""
    ╔══════════════════════════════════════════╗
    ║     ACCESS CONTROL PROTECTOR              ║
    ║     Password-Gated Content                ║
    ╚══════════════════════════════════════════╝
    """)

    lockout = load_lockout()
    now = time.time()

    if lockout.get("locked_until", 0) > now:
        remaining = int(lockout["locked_until"] - now)
        logger.warning(f"Account locked. Try again in {remaining} seconds")
        return False

    if lockout.get("attempts", 0) >= MAX_ATTEMPTS:
        lockout["locked_until"] = now + LOCKOUT_SECONDS
        lockout["attempts"] = 0
        save_lockout(lockout)
        logger.warning(f"Too many attempts. Locked for {LOCKOUT_SECONDS} seconds")
        return False

    stored_hash = hash_password("LabAccess2026!")

    if len(sys.argv) > 1:
        password = sys.argv[1]
    else:
        password = input("  Enter password: ")

    if verify_password(password, stored_hash):
        logger.success("Access granted")
        lockout["attempts"] = 0
        save_lockout(lockout)
        print("\n  === PROTECTED CONTENT ===")
        print("  This is where your protected payload goes.")
        print("  Example: exec(zlib.decompress(b'...'))")
        print("  ==========================\n")
        logger.save_report()
        return True
    else:
        lockout["attempts"] = lockout.get("attempts", 0) + 1
        remaining = MAX_ATTEMPTS - lockout["attempts"]
        save_lockout(lockout)
        logger.error(f"Access denied. {remaining} attempts remaining")
        logger.save_report()
        return False


if __name__ == "__main__":
    check_access()
