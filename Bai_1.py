branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))

        print(f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng")

# Cách duyệt này đang khiến báo cáo gom dữ liệu theo từng tháng.
# Theo nghiệp vụ, vòng lặp ngoài nên duyệt theo chi nhánh, vòng lặp trong nên duyệt theo tháng.
# Tuy nhiên nếu không dùng mảng mà chỉ thay đổi cách duyệt theo code ban đầu thì sẽ khiến biến
# revenue chỉ lưu giá trị cuối cùng được nhập.
# => Nếu muốn dữ liệu in ra hợp lí mà không dùng mảng thì nên nhập đến đâu in ra đến đấy
