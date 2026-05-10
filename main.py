import speedtest
import socket
import os
import requests
import subprocess
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def show_header():
    print("      NETWORK ENGINEERING TOOLBOX v2.6 (Cyber-Sec Edition)   ")


def get_banner(s):
    try:
        s.send(b'Hello\r\n')
        banner = s.recv(1024).decode().strip()
        return "".join(char for char in banner if ord(char) < 128).replace('\n', ' ')
    except:
        return "Brak danych (Banner hidden)"

def ping_scan(ip):
    param = '-n' if os.name == 'nt' else '-c'
    command = ['ping', param, '1', '-w', '200', ip]
    try:
        result = subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if result.returncode == 0:
            return f" ONLINE: {ip:15}"
    except:
        pass
    return None

def run_discovery():
    print("\n" + "-" * 40 + "\n SKANOWANIE SIECI LOKALNEJ\n" + "-" * 40)
    base_ip = input("Podaj bazę IP (np. 192.168.1.): ")
    if not base_ip.endswith('.'): base_ip += '.'
    ips = [f"{base_ip}{i}" for i in range(1, 255)]
    with ThreadPoolExecutor(max_workers=100) as executor:
        results = list(executor.map(ping_scan, ips))
    for res in results:
        if res: print(res)
    input("\nNaciśnij Enter...")

def run_security_audit():
    print("\n" + "-" * 40 + "\n AUDYT BEZPIECZEŃSTWA + BANNER GRABBING\n" + "-" * 40)
    target = input("Podaj IP urządzenia do audytu: ")
    ports = {21: "FTP", 22: "SSH", 80: "HTTP", 443: "HTTPS", 8291: "WinBox", 3389: "RDP"}

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    raport = [f"RAPORT AUDYTU v2.6\nCel: {target}\nData: {timestamp}\n" + "-" * 50 + "\n"]

    print(f"Skanowanie {target}...\n")
    for port, service in ports.items():
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2.0)
        result = s.connect_ex((target, port))

        if result == 0:
            banner = get_banner(s)
            status_line = f"Port {port:5} ({service:10}): OTWARTY | Info: {banner}"
            print(status_line)
            raport.append(status_line + "\n")
        else:
            print(f"Port {port:5} ({service:10}):  Zamknięty")
        s.close()

    filename = f"audyt_{target.replace('.', '_')}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(raport)
    print(f"\n Wyniki zapisano w: {filename}")
    input("\nNaciśnij Enter...")

def run_geolocator():
    ip = input("\n Podaj IP: ")
    try:
        data = requests.get(f"http://ip-api.com/json/{ip}").json()
        if data['status'] == 'success':
            print(f" {data['query']} -> {data['country']}, {data['city']} (ISP: {data['isp']})")
    except:
        print(" Błąd GeoIP.")
    input("\nNaciśnij Enter...")

def run_speed_test():
    print("\n TEST PRĘDKOŚCI...")
    try:
        st = speedtest.Speedtest()
        st.get_best_server()
        print(f" Download: {st.download() / 1e6:.2f} Mbps | Upload: {st.upload() / 1e6:.2f} Mbps")
    except:
        print(" Błąd Speedtest.")
    input("\nNaciśnij Enter...")

def main():
    while True:
        clear_screen()
        show_header()
        print(" 1.  Discovery  | 2.  Audit (Banners) | 3.  GeoIP | 4.  Speed | 5.  Wyjście")
        choice = input("\nWybierz opcję: ")
        if choice == '1':
            run_discovery()
        elif choice == '2':
            run_security_audit()
        elif choice == '3':
            run_geolocator()
        elif choice == '4':
            run_speed_test()
        elif choice == '5':
            break

if __name__ == "__main__":
    main()