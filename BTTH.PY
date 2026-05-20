
while True:

    employee_count = int(input("\nNhập số lượng nhân viên: "))

    for employee_number in range(1, employee_count + 1):

        print("\n--- Nhân viên số", employee_number, "---")

        employee_name = input("Nhập tên nhân viên: ")
        working_days = int(input("Nhập số ngày đi làm: "))

        print("\n===== THÔNG TIN NHÂN VIÊN =====")
        print("Tên nhân viên:", employee_name)
        print("Số ngày đi làm:", working_days)

        if working_days < 20:
            print("Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("Đánh giá: Nhân viên chuyên cần tốt")

    continue_program = input(
        "\nTiếp tục chương trình? (y/n): "
    )

    if continue_program == "n":
        print("\nChương trình đã kết thúc!")
        break