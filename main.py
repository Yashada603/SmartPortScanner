from scanner import scan_ports
from banner import grab_banner
from report import save_report
from utils import get_risk

def main():
    target = input("Enter target (IP or domain): ")
    ports = range(1, 1025)

    print(" Starting Advanced Scan...\n")

    open_ports = scan_ports(target, ports)

    results = {}

    for port in open_ports:
        banner = grab_banner(target, port)
        risk = get_risk(port)

        results[port] = {
            "banner": banner,
            "risk": risk
        }

        print(f"[+] Port {port} | {banner} | Risk: {risk[0]}")

    save_report(target, results)

    print("\n✅ Scan finished. Report saved!")

if __name__ == "__main__":
    main()