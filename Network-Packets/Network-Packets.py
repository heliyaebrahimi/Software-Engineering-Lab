from scapy.all import get_if_list, sniff, IP, TCP, UDP, ICMP


def show_packet(packet, packet_number):
    """اطلاعات مهم یک بسته را نمایش می‌دهد."""

    print(f"\n--- Packet {packet_number} ---")

    if IP in packet:
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)
        print("Protocol:", packet[IP].proto)

        if TCP in packet:
            print("Protocol name: TCP")
            print("Source port:", packet[TCP].sport)
            print("Destination port:", packet[TCP].dport)

        elif UDP in packet:
            print("Protocol name: UDP")
            print("Source port:", packet[UDP].sport)
            print("Destination port:", packet[UDP].dport)

        elif ICMP in packet:
            print("Protocol name: ICMP")
            print("Ports: Not available")

        else:
            print("Protocol name: Other IP protocol")
            print("Ports: Not available")

    else:
        print("This packet does not contain an IPv4 header.")

    print("Packet size:", len(packet), "bytes")


def main():
    print("===== Network Packet Viewer =====")

    interfaces = get_if_list()

    if not interfaces:
        print("No network interfaces were found.")
        return

    print("\nAvailable network interfaces:")
    for index, interface in enumerate(interfaces):
        print(f"{index + 1}. {interface}")

   
    try:
        choice = int(input("\nChoose an interface number: "))

        if choice < 1 or choice > len(interfaces):
            print("Invalid interface number.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    selected_interface = interfaces[choice - 1]
    print("\nSelected interface:", selected_interface)
    print("Waiting to capture 100 packets...")
    print("Press Ctrl+C to stop if needed.")

    try:
        packets = sniff(
            iface=selected_interface,
            count=100,
            store=True
        )

        
        for packet_number, packet in enumerate(packets, start=1):
            show_packet(packet, packet_number)

        print(f"\nCapture finished. Total packets: {len(packets)}")

    except PermissionError:
        print("Permission denied. Run the terminal as Administrator/root.")
    except Exception as error:
        print("An error occurred:", error)


if __name__ == "__main__":
    main()
