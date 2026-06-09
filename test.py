# ==============================
# QUẢN LÝ CHUYẾN XE CLI
# ==============================

trips = [
    {
        "id": "CX001",
        "route": "Sai Gon - Da Lat",
        "ticket_price": 300000,
        "empty_seats": 5,
        "total_seats": 40,
        "revenue": 10500000,
        "status": "Hut khach"
    },
    {
        "id": "CX002",
        "route": "Ha Noi - Hai Phong",
        "ticket_price": 150000,
        "empty_seats": 35,
        "total_seats": 40,
        "revenue": 750000,
        "status": "E khach"
    }
]


# ==============================
# HÀM PHÂN LOẠI TRẠNG THÁI
# ==============================
def classify_status(empty_seats, total_seats):
    if empty_seats == 0:
        return "Het ve"

    ratio = empty_seats / total_seats

    if ratio < 0.15:
        return "Hut khach"
    elif ratio <= 0.8:
        return "Binh thuong"
    else:
        return "E khach"


# ==============================
# CẬP NHẬT DOANH THU + TRẠNG THÁI
# ==============================
def update_trip_info(trip):
    sold_seats = trip["total_seats"] - trip["empty_seats"]

    trip["revenue"] = sold_seats * trip["ticket_price"]

    trip["status"] = classify_status(
        trip["empty_seats"],
        trip["total_seats"]
    )


# ==============================
# MENU
# ==============================
def menu():
    print("\n" + "=" * 70)
    print("         HE THONG QUAN LY CHUYEN XE")
    print("=" * 70)
    print("1. Hien thi danh sach chuyen xe")
    print("2. Them chuyen xe moi")
    print("3. Dat ve")
    print("4. Xoa chuyen xe")
    print("5. Tim kiem chuyen xe")
    print("6. Thong ke trang thai")
    print("7. Ra soat lai du lieu")
    print("8. Thoat")
    print("=" * 70)


# ==============================
# HIỂN THỊ DANH SÁCH
# ==============================
def display_trips():
    if len(trips) == 0:
        print("Danh sach chuyen xe rong!")
        return

    print("\n")
    print("-" * 130)
    print(
        f"{'Ma CX':<10}"
        f"{'Tuyen duong':<30}"
        f"{'Gia ve':<15}"
        f"{'Ghe trong':<12}"
        f"{'Tong ghe':<12}"
        f"{'Doanh thu':<20}"
        f"{'Trang thai':<15}"
    )
    print("-" * 130)

    for trip in trips:
        print(
            f"{trip['id']:<10}"
            f"{trip['route']:<30}"
            f"{trip['ticket_price']:<15,}"
            f"{trip['empty_seats']:<12}"
            f"{trip['total_seats']:<12}"
            f"{trip['revenue']:<20,}"
            f"{trip['status']:<15}"
        )

    print("-" * 130)


# ==============================
# THÊM CHUYẾN XE
# ==============================
def add_trip():
    trip_id = input("Nhap ma chuyen xe: ").strip()

    if trip_id == "":
        print("Ma chuyen xe khong duoc rong!")
        return

    for trip in trips:
        if trip["id"] == trip_id:
            print("Ma chuyen xe da ton tai!")
            return

    route = input("Nhap tuyen duong: ").strip()

    if route == "":
        print("Tuyen duong khong duoc rong!")
        return

    try:
        price = int(input("Nhap gia ve: "))
        total_seats = int(input("Nhap tong so ghe: "))

        if price <= 0 or total_seats <= 0:
            print("Gia ve va tong ghe phai > 0")
            return

    except ValueError:
        print("Du lieu khong hop le!")
        return

    new_trip = {
        "id": trip_id,
        "route": route,
        "ticket_price": price,
        "empty_seats": total_seats,
        "total_seats": total_seats,
        "revenue": 0,
        "status": classify_status(total_seats, total_seats)
    }

    trips.append(new_trip)

    print("Them chuyen xe thanh cong!")


# ==============================
# ĐẶT VÉ
# ==============================
def book_ticket():
    trip_id = input("Nhap ma chuyen xe: ").strip()

    found_trip = None

    for trip in trips:
        if trip["id"] == trip_id:
            found_trip = trip
            break

    if found_trip is None:
        print("Khong tim thay chuyen xe!")
        return

    try:
        quantity = int(input("Nhap so luong ve dat: "))

        if quantity <= 0:
            print("So luong ve phai > 0")
            return

    except ValueError:
        print("Du lieu khong hop le!")
        return

    if quantity > found_trip["empty_seats"]:
        print("So ve dat vuot qua ghe trong!")
        return

    found_trip["empty_seats"] -= quantity

    update_trip_info(found_trip)

    print("Dat ve thanh cong!")
    print(f"Ghe trong con lai: {found_trip['empty_seats']}")


# ==============================
# XÓA CHUYẾN XE
# ==============================
def delete_trip():
    trip_id = input("Nhap ma chuyen xe can xoa: ").strip()

    index_delete = -1

    for i in range(len(trips)):
        if trips[i]["id"] == trip_id:
            index_delete = i
            break

    if index_delete == -1:
        print("Khong tim thay chuyen xe!")
        return

    confirm = input(
        "Ban co chac muon xoa chuyen xe nay khoi lich trinh khong? (Y/N): "
    ).upper()

    if confirm == "Y":
        trips.pop(index_delete)
        print("Da xoa thanh cong!")
    else:
        print("Da huy thao tac.")


# ==============================
# TÌM KIẾM
# ==============================
def search_trip():
    keyword = input(
        "Nhap ma CX hoac tuyen duong can tim: "
    ).strip()

    result = []

    for trip in trips:
        if (
            keyword.lower() == trip["id"].lower()
            or
            keyword.lower() in trip["route"].lower()
        ):
            result.append(trip)

    if len(result) == 0:
        print("Khong tim thay du lieu!")
        return

    print("-" * 130)

    for trip in result:
        print(
            f"{trip['id']} | "
            f"{trip['route']} | "
            f"{trip['ticket_price']:,} | "
            f"{trip['empty_seats']} | "
            f"{trip['total_seats']} | "
            f"{trip['revenue']:,} | "
            f"{trip['status']}"
        )


# ==============================
# THỐNG KÊ
# ==============================
def statistics():
    het_ve = 0
    hut_khach = 0
    binh_thuong = 0
    e_khach = 0

    for trip in trips:

        if trip["status"] == "Het ve":
            het_ve += 1

        elif trip["status"] == "Hut khach":
            hut_khach += 1

        elif trip["status"] == "Binh thuong":
            binh_thuong += 1

        elif trip["status"] == "E khach":
            e_khach += 1

    print("\n===== THONG KE =====")
    print("Het ve:", het_ve)
    print("Hut khach:", hut_khach)
    print("Binh thuong:", binh_thuong)
    print("E khach:", e_khach)


# ==============================
# RÀ SOÁT LẠI TOÀN BỘ DỮ LIỆU
# ==============================
def review_data():
    for trip in trips:
        update_trip_info(trip)

    print("Da cap nhat lai toan bo doanh thu va trang thai!")


# ==============================
# MAIN
# ==============================
while True:

    menu()

    choice = input("Chon chuc nang: ")

    match choice:

        case "1":
            display_trips()

        case "2":
            add_trip()

        case "3":
            book_ticket()

        case "4":
            delete_trip()

        case "5":
            search_trip()

        case "6":
            statistics()

        case "7":
            review_data()

        case "8":
            print("Cam on ban da su dung he thong!")
            break

        case _:
            print("Lua chon khong hop le!")