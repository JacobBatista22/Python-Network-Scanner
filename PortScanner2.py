import socket

target = input('Enter Target IP: ')
start_port = int(input('Enter Start Port: '))
end_port = int(input('Enter End Port: '))

print (f"\n-- Scanning Target IP: {target}\n, From Port: {start_port}\n, To End Port: {end_port}\n")
for port in range(start_port, end_port + 1):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.1)

    status = s.connect_ex((target, port))
    if status == 0:
        try:
            service = socket.getservbyname(port, 'tcp')
        except:
                try:
                    s.send(b'Hello\r\n')
                    banner = s.recv(1024).decode().strip()
                    service = f"Banner: {banner}" if banner else "Unknown Service"
                except:
                    service = "Unknown Service"
        print(f"[+] Port {port} is OPEN  | Service: {service}")
    s.close()
print("\n-- Scan Completed --")


