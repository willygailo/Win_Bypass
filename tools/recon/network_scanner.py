# =============================================
# NETWORK SCANNER
# Port scanner & service detection
# For authorized pentesting only
# =============================================

import os
import sys
import socket
import subprocess
import concurrent.futures

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from core.pentest_logger import PentestLogger

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 111: "RPC", 135: "MSRPC", 139: "NetBIOS",
    143: "IMAP", 443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S",
    1433: "MSSQL", 1434: "MSSQL Browser", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 5900: "VNC", 8080: "HTTP-Alt", 8443: "HTTPS-Alt",
}


def run_cmd(cmd, timeout=30):
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, timeout=timeout
        )
        return result.stdout.strip()
    except Exception:
        return ""


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"


def scan_port(host, port, timeout=1):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception:
        return False


def grab_banner(host, port, timeout=2):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((host, port))
        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        return banner[:200]
    except Exception:
        return ""


def scan_host(host, ports=None, threads=100, timeout=1):
    if ports is None:
        ports = sorted(COMMON_PORTS.keys())

    open_ports = {}

    def check_port(port):
        if scan_port(host, port, timeout):
            return port
        return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {executor.submit(check_port, p): p for p in ports}
        for future in concurrent.futures.as_completed(futures):
            result = future.result()
            if result:
                service = COMMON_PORTS.get(result, "Unknown")
                banner = grab_banner(host, result)
                open_ports[result] = {"service": service, "banner": banner}

    return open_ports


def ping_host(host):
    output = run_cmd(f"ping -n 1 -w 1000 {host}")
    return "TTL=" in output


def get_arp_table():
    output = run_cmd("arp -a")
    entries = []
    if output:
        for line in output.split("\n"):
            parts = line.split()
            if len(parts) >= 3 and "." in parts[0] and "-" in parts[1]:
                entries.append({
                    "ip": parts[0],
                    "mac": parts[1],
                    "type": parts[2] if len(parts) > 2 else "",
                })
    return entries


def scan_network(network_prefix=None):
    """Scan local network for live hosts and open ports."""
    if network_prefix is None:
        local_ip = get_local_ip()
        network_prefix = ".".join(local_ip.split(".")[:-1])

    logger = PentestLogger("network_scanner")
    logger.info(f"Scanning network: {network_prefix}.0/24")

    live_hosts = []
    for i in range(1, 255):
        host = f"{network_prefix}.{i}"
        if ping_host(host):
            live_hosts.append(host)
            logger.success(f"Host alive: {host}")

    logger.info(f"Live hosts found: {len(live_hosts)}")

    all_results = {}
    for host in live_hosts[:10]:
        logger.info(f"Scanning ports on {host}...")
        open_ports = scan_host(host)
        if open_ports:
            all_results[host] = open_ports
            for port, info in open_ports.items():
                logger.finding(f"{host}:{port} - {info['service']}")

    arp = get_arp_table()
    logger.info(f"ARP table entries: {len(arp)}")

    logger.save_report({"live_hosts": live_hosts, "ports": all_results, "arp": arp})
    return all_results


def interactive_mode():
    print("""
    ╔══════════════════════════════════════════╗
    ║     NETWORK SCANNER                       ║
    ║     Port Scan & Service Detection         ║
    ╚══════════════════════════════════════════╝
    """)

    print("  [1] Scan local network")
    print("  [2] Scan specific host")
    print("  [3] Quick port scan (common ports)")
    print("  [4] View ARP table")
    print("  [0] Back")

    choice = input("\n  Select: ").strip()

    if choice == "1":
        prefix = input("  Network prefix (e.g., 192.168.1 or Enter for auto): ").strip()
        scan_network(prefix if prefix else None)

    elif choice == "2":
        host = input("  Target host/IP: ").strip()
        if not host:
            return
        logger = PentestLogger("host_scan")
        logger.info(f"Scanning {host}...")
        is_alive = ping_host(host)
        if not is_alive:
            logger.warning(f"Host {host} did not respond to ping (may still have open ports)")

        ports_input = input("  Custom ports? (comma-separated or Enter for common): ").strip()
        ports = None
        if ports_input:
            ports = [int(p.strip()) for p in ports_input.split(",")]

        results = scan_host(host, ports)
        for port, info in results.items():
            logger.finding(f"Port {port}: {info['service']}")
            if info["banner"]:
                logger.info(f"  Banner: {info['banner'][:100]}")

        if not results:
            logger.info("No open ports found")
        logger.save_report({"host": host, "ports": results})

    elif choice == "3":
        host = input("  Target host: ").strip()
        if not host:
            return
        logger = PentestLogger("quick_scan")
        results = scan_host(host, list(COMMON_PORTS.keys()))
        for port, info in results.items():
            logger.finding(f"Port {port}: {info['service']}")
        logger.save_report({"host": host, "ports": results})

    elif choice == "4":
        logger = PentestLogger("arp_table")
        arp = get_arp_table()
        for entry in arp:
            logger.info(f"{entry['ip']} | {entry['mac']} | {entry['type']}")
        logger.save_report({"arp": arp})


if __name__ == "__main__":
    interactive_mode()
