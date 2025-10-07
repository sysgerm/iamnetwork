import random
import os

def get_mac():
    known_ouis = {
        "Cisco": ["00:1A:2F", "00:1B:54", "00:1E:49", "00:22:90", "00:25:83", "00:30:94"],
        "Aruba": ["00:1A:4B", "00:23:7D", "00:25:B3", "18:60:24", "A0:36:9F"],
        "Juniper": ["00:05:85", "00:0C:29", "00:17:CB", "00:1B:E9"],
        "Ubiquiti": ["00:15:6D", "24:A4:3C", "44:D9:E7", "F0:9F:C2"],
        "TP-Link": ["50:C7:BF", "60:E3:27", "74:DA:38", "84:D8:1B", "B0:4E:26"],
        "Netgear": ["00:04:96", "00:0F:B5", "00:1F:33", "00:22:3F", "5C:33:8E"],
        "Fortinet": ["00:09:0F", "00:0C:29", "00:1B:DB", "00:22:93", "00:24:89"],
        "D-Link": ["00:05:5D", "00:13:46", "00:19:5B", "00:21:91", "00:24:01"],
        "Linksys": ["00:12:17", "00:14:BF", "00:16:B6", "00:18:39", "00:1D:7E"]
    }

    used_mac = []

    for vendor, ouis in known_ouis.items():
        chosen_oui = random.choice(ouis)
        full_mac = chosen_oui + ":" + ":".join(f"{random.randint(0, 255):02X}" for _ in range(3))
        if full_mac not in used_mac:
            used_mac.append(full_mac)
            return full_mac

    return None

def set_mac(interface, new_mac):
    os.system(f"sudo ifconfig {interface} down")
    os.system(f"sudo ifconfig {interface} hw ether {new_mac}")
    os.system(f"sudo ifconfig {interface} up")

def change_mac():
    new_mac = get_mac()
    if new_mac:
        print(f"Generated MAC Address: {new_mac}")
        print("Changing MAC address...")
        interface = input("Enter the network interface (e.g., eth0, wlan0): ")
        set_mac(interface, new_mac)
        print(f"MAC address changed to {new_mac} on interface {interface}")
    else:
        print("Failed to generate a new MAC address.")

if __name__ == "__main__":
    change_mac()
