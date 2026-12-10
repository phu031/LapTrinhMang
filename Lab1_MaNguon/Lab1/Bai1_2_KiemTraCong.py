# Lab 1 - Bài 1.2: Kiểm tra cổng TCP (tạo bắt tay ba bước và gói RST)
# Mở cổng để thử : python Bai1_2_KiemTraCong.py listen 9121
# Kiểm tra cổng  : python Bai1_2_KiemTraCong.py localhost 9121
import socket
import sys


# Mở cổng và chờ kết nối (nhấn Ctrl+C để dừng)
def listen(port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", port))
    server.listen()
    print(f"[listen] Đang lắng nghe 127.0.0.1:{port} (Ctrl+C để dừng)")
    while True:
        client, remote = server.accept()
        print(f"[listen] Có kết nối từ {remote[0]}:{remote[1]}")
        client.close()


# Thử kết nối TCP: OPEN (mở), CLOSED (nhận RST), FILTERED (không phản hồi)
def port_check(host, port, timeout_ms):
    print(f"[port-check] Kiểm tra {host}:{port} (thời gian chờ {timeout_ms} ms)")
    infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    for family, _, _, _, sockaddr in infos:
        ho = "INET" if family == socket.AF_INET else "INET6"
        print(f"  {ho:<6} {sockaddr[0]}")

    state = "FILTERED"
    for family, _, _, _, sockaddr in infos:
        a = sockaddr[0]
        s = socket.socket(family, socket.SOCK_STREAM)
        s.settimeout(timeout_ms / 1000)
        try:
            s.connect((a, port))                       # bắt tay ba bước
            print(f"[port-check] {a} cổng {port}: kết nối thành công")
            return "OPEN"
        except ConnectionRefusedError:
            print(f"[port-check] {a} cổng {port}: bị từ chối (RST)")
            state = "CLOSED"
        except TimeoutError:
            print(f"[port-check] {a} cổng {port}: hết thời gian chờ")
        finally:
            s.close()
    return state


sys.stdout.reconfigure(encoding="utf-8")              # in đúng tiếng Việt
args = sys.argv[1:]
if len(args) < 2:
    print("Cách dùng: python Bai1_2_KiemTraCong.py listen <cổng>  hoặc  python Bai1_2_KiemTraCong.py <máy> <cổng>")
    sys.exit()

port = int(args[1])
if args[0] == "listen":
    listen(port)
else:
    print(f"[port-check] Kết quả: {args[0]}:{port} -> {port_check(args[0], port, 2000)}")