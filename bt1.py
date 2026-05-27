# PHÂN TÍCH LỖI

# Chương trình cũ duyệt theo tháng trước nên dữ liệu
# bị hiển thị xen kẽ giữa các chi nhánh.
# Sai:
# for month:
#     for branch:
# Đúng theo nghiệp vụ:
# - Vòng ngoài: duyệt chi nhánh
# - Vòng trong: duyệt tháng


# SỬA LỖI

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

for branch in range(1, branch_count + 1):

    for month in range(1, month_count + 1):

        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

        print(
            f"Chi nhánh {branch}, tháng {month}: "
            f"{revenue} triệu đồng"
        )