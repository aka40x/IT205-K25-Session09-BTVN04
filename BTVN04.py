# (1) PHÂN TÍCH VÀ THIẾT KẾ

# Input:
# - choice (int): lựa chọn menu
# - position (int): vị trí đơn hàng
# - order_code (str): mã đơn hàng
# - status (str): trạng thái đơn hàng

# Output:
# - Danh sách đơn hàng
# - Kết quả thêm, sửa, xóa
# - Thống kê số lượng đơn theo trạng thái

# Giải pháp:
# - Dùng list để lưu đơn hàng
# - append() để thêm
# - gán qua index để sửa
# - pop() để xóa theo vị trí
# - strip(), upper() để chuẩn hóa dữ liệu
# - kiểm tra vị trí hợp lệ trước khi sửa/xóa
# - dùng while True để chạy menu

# Thuật toán:
# 1. Hiển thị menu chính.
# 2. Nhập lựa chọn.
# 3. Thực hiện chức năng tương ứng.
# 4. Nếu chọn cập nhật thì mở menu con.
# 5. Thêm, sửa, xóa đơn hàng theo yêu cầu.
# 6. Thống kê số lượng đơn theo trạng thái.
# 7. Lặp lại đến khi chọn thoát.


# (2) TRIỂN KHAI CODE

order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice == 1:
        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")
        else:
            print("Danh sách đơn hàng hiện tại:")
            for index, order in enumerate(order_list, start=1):
                print(f"{index}. {order}")

    elif choice == 2:
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ")

            if not sub_choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                continue

            sub_choice = int(sub_choice)

            if sub_choice == 1:
                order_code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái: ").strip().upper()

                order = f"{order_code} - {status}"
                order_list.append(order)

                print("Thêm đơn hàng thành công!")

            elif sub_choice == 2:
                position = input("Nhập vị trí cần sửa: ")

                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                order_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                status = input("Nhập trạng thái mới: ").strip().upper()

                order_list[position - 1] = f"{order_code} - {status}"

                print("Cập nhật thành công!")

            elif sub_choice == 3:
                position = input("Nhập vị trí cần xóa: ")

                if not position.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                position = int(position)

                if position < 1 or position > len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                    continue

                deleted_order = order_list.pop(position - 1)

                print("Đơn hàng đã xóa:", deleted_order)

            elif sub_choice == 4:
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    elif choice == 3:
        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:
            status = order.split(" - ")[1]

            if status == "PENDING":
                pending += 1
            elif status == "DELIVERING":
                delivering += 1
            elif status == "COMPLETED":
                completed += 1
            elif status == "CANCELLED":
                cancelled += 1

        print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)
        print("Tổng số đơn hàng:", len(order_list))

    elif choice == 4:
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")