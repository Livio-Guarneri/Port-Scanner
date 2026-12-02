import socket
import time
from concurrent.futures import ThreadPoolExecutor

ports_connu = {20: "FTP", 21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS", 67: "DHCP", 68: "DHCP", 80: "HTTP", 110: "POP3", 123: "NTP", 143: "IMAP", 161: "SNMP", 443: "HTTPS"}

def scannerInput():
    while True:
        ip = input("Veuillez entrée l'adresse IP à scanner: ").strip()
        print("")
        ipTab = ip.split(".")
        if len(ipTab) != 4:
            print("L'adresse IP est invalide")
            print("")
        else:
            try:
                flag = True
                for value in ipTab:
                    value = int(value)
                    if value < 0 or value > 255:
                        print("Les nombres dans l'adresse ne sont pas valides")
                        print("")
                        flag = False
                        break
                if flag:
                    return ip
            except ValueError:
                print("Une adresse ne contient que des nombres et des points")
                print("")
        
def analyse(cible):
    while True:
        bornInf = input("Veuillez entrée la borne inférieur de port a scanner: ")
        print("")
        try:
            bornInf = int(bornInf)
            if bornInf < 1:
                print("La borne ne peut pas etre inferieur a 1")
                print("")
            elif bornInf > 65535:
                print("La borne ne peut pas etre supérieur a 65535")
                print("")
            else:
                break
        except ValueError:
            print("La valeur doit etre un entier")
            print("")
    while True:
        bornSup = input("Veuillez entrée la borne supérieur de port a scanner: ")
        print("")
        try:
            bornSup = int(bornSup)
            flag = True
            if bornSup < bornInf:
                print("La borne supérieur ne peut pas etre plus petite que la borne inferieur")
                print("")
                flag = False
            if bornSup < 1:
                print("La borne ne peut pas etre inferieur a 1")
                print("")
            elif bornSup > 65535:
                print("La borne ne peut pas etre supérieur a 65535")
                print("")
            else:
                if flag:
                    break
        except ValueError:
            print("La valeur doit etre un entier")
            print("")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(bornInf, bornSup+1):
            executor.submit(scannerPort, cible, port)
    

def scannerPort(cible, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        if sock.connect_ex((cible, port)) == 0:
            if port in ports_connu:
                print(f"{port}-{ports_connu[port]}: Ouvert")
            else:
                print(f"{port}: Ouvert")


cible = scannerInput()
debut = time.time()
analyse(cible)
fin = time.time()
print(f"Temps écoulé: {fin-debut}s")