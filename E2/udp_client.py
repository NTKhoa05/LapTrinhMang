import socket

# Cấu hình
SERVER_IP = '127.0.0.1'
SERVER_PORT = 8888
TIMEOUT = 2  # Thời gian chờ tối đa (giây)

client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# KỸ THUẬT TỐI ƯU: Thiết lập thời gian chờ (Timeout)
client_socket.settimeout(TIMEOUT)

print("--- CLIENT UDP TIN CẬY (Stop-and-Wait) ---")
print("Nhập tin nhắn để gửi (Gõ 'exit' để thoát)")

while True:
    msg = input("\nBạn: ")
    if msg == 'exit':
        break

    # Gán số thứ tự cho gói tin (để đơn giản demo mình dùng chính nội dung tin)
    data = msg.encode()
    
    while True: # Vòng lặp gửi lại
        try:
            # 1. Gửi tin đi
            client_socket.sendto(data, (SERVER_IP, SERVER_PORT))
            print(f"[Đang gửi] '{msg}'... Chờ ACK...")

            # 2. Chờ phản hồi (ACK)
            ack, addr = client_socket.recvfrom(1024)
            print(f"[Thành công] Server phản hồi: {ack.decode()}")
            
            break # Nhận được rồi thì thoát vòng lặp gửi lại

        except socket.timeout:
            # Xử lý khi hết giờ (Timeout)
            print(f">>> [HẾT GIỜ] Không thấy Server trả lời. Đang gửi lại gói tin '{msg}'...")
        
        except ConnectionResetError:
            # [MỚI] Xử lý lỗi WinError 10054 (Server bị tắt)
            print(f">>> [LỖI MẠNG] Server đang offline. Đang thử gửi lại sau 2s...")
            import time
            time.sleep(2) # Nghỉ 2 giây rồi thử lại

client_socket.close()