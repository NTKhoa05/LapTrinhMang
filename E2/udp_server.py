import socket
import random

# Cấu hình Server
HOST = '127.0.0.1'
PORT = 8888

# Tạo socket UDP
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server_socket.bind((HOST, PORT))

print(f"--- SERVER UDP ĐANG CHẠY TẠI {HOST}:{PORT} ---")
print("Đang chờ tin nhắn...")

while True:
    try:
        # 1. Nhận dữ liệu từ Client
        message, client_addr = server_socket.recvfrom(1024)
        msg_decoded = message.decode()
        
        print(f"\n[Nhận] Gói tin từ {client_addr}: {msg_decoded}")

        # --- GIẢ LẬP MẠNG KÉM (DEMO TỐI ƯU HÓA) ---
        # Random tỉ lệ 30% bị mất gói tin (Server lờ đi không trả lời)
        if random.random() < 0.3:
            print(">>> [SỰ CỐ GIẢ LẬP] Gói tin bị mất trên đường truyền! (Server không gửi ACK)")
            continue  # Bỏ qua, không gửi ACK để ép Client phải gửi lại
        # -------------------------------------------

        # 2. Gửi xác nhận (ACK) lại cho Client
        ack_msg = f"ACK cho: {msg_decoded}"
        server_socket.sendto(ack_msg.encode(), client_addr)
        print(f"[Gửi] Đã gửi xác nhận (ACK) về cho Client.")

    except Exception as e:
        print(f"Lỗi: {e}")