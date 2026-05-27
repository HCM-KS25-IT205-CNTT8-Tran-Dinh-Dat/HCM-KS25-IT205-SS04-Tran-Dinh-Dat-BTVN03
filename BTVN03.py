target_bill = int(input("Nhập số lượng hoá đơn trong ca: "))
max_bill = 0
min_bill = 0
if target_bill < 0:
    print("Số lượng hoá đơn không hợp lệ! Vui lòng nhập số nguyên dương.")
else:
    for i in range(target_bill):
        price = int(input(f"Nhập tổng số tiền của hoá đơn {i + 1}: "))
        if price < 0:
            print("Số tiền hoá đơn không hợp lệ! Vui lòng nhập số nguyên dương.")
        else:
            if price > max_bill:
                max_bill = price
            if price < min_bill or min_bill == 0:
                min_bill = price
    print("---KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE----")
    print("Hoá đơn có giá trị cao nhất:", max_bill, "VNĐ")
    print("Hoá đơn có giá trị thấp nhất:", min_bill, "VNĐ")