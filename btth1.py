raws_log = []
processed_log = []
def menu():
    menu_title = f" SECURITY LOG ANALYZER ".center(50,"=")

    print(f"""
{menu_title}
1. Nhập và làm sạch dữ liệu log thô
2. Lọc các log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
{"=" * len(menu_title)}
""")
def input_data():
    global raws_log
    print("--- Nạp dữ liệu log ---")
    log_input = input("Nhập chuỗi log thô (cách nhau bởi dấu;): ")
    log = str.maketrans("","","!@#$")
    clean_log = log_input.translate(log)
    raws_log = clean_log.split(";")
    print(f"Đã làm sạch dữ liệu vào biến toàn cục raws_log")
def filter_data():
    global raws_log, processed_log
    print("--- Lọc cảnh báo ---")
    processed_log = []

    for log in raws_log:
        if "ERROR" in log.upper() or "CRITICAL" in log.upper():
            processed_log.append(log)

    print(f"Tìm thấy {len(processed_log)} cảnh báo nguy hiểm:")

    for log in processed_log:
        print("-", log)
def mask_ip():
    global processed_log

    print("--- MÃ HÓA IP ---")

    if not processed_log:
        print("Chưa có dữ liệu lọc. Hãy chọn chức năng 2 trước.")
        return

    masked_logs = []

    for log in processed_log:
        words = log.split()

        for i in range(len(words)):
            if words[i].count(".") == 3:
                ip_parts = words[i].split(".")
                words[i] = ".".join(ip_parts[:2]) + ".*.*"

        masked_logs.append(" ".join(words))

    print("Báo cáo log an toàn:")

    for i, log in enumerate(masked_logs, start=1):
        print(f"{i}. {log}")

    return masked_logs
def main():
    while True:
        menu()
        choice = input("Chọn chức năng (1-4): ")
        match choice:
            case "1":
                input_data()
            case "2":
                filter_data()
            case "3":
                mask_ip()
            case "4":
                print("Đóng hệ thống!!!")
                break
            case _:
                print("Lựa chọn không hợp lệ!!!")
main()