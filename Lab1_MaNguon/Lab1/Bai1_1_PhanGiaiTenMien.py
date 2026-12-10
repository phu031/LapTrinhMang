# Lab 1 - Bài 1.1: Phân giải tên miền (tạo gói DNS để quan sát bằng Wireshark)
# Chạy: python Bai1_1_PhanGiaiTenMien.py localhost example.com khong-ton-tai.invalid ::1
import socket
import sys


def resolve_host(name):
    try:
        # hệ điều hành gửi truy vấn DNS
        infos = socket.getaddrinfo(name, None, type=socket.SOCK_STREAM)
        for family, _, _, _, sockaddr in infos:
            ho = "INET" if family == socket.AF_INET else "INET6"
            print(f"  {ho:<6} {sockaddr[0]}")
        return [sockaddr[0] for _, _, _, _, sockaddr in infos]
    except socket.gaierror as e:                       # tên không tồn tại
        ten_loi = "HostNotFound" if e.errno in (11001, -2) else e.strerror
        print(f"[resolve] Không phân giải được {name} (mã lỗi {e.errno}: {ten_loi})")
        return []


sys.stdout.reconfigure(encoding="utf-8")              # in đúng tiếng Việt
args = sys.argv[1:]
if len(args) == 0:
    args = ["example.com"]                             # không có tham số thì dùng example.com

for name in args:
    print(f"[resolve] Phân giải tên: {name}")
    addrs = resolve_host(name)
    print(f"[resolve] {name} -> {len(addrs)} địa chỉ")