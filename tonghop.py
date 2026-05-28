branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

print("======= HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =======")
print("1. Hiển thị báo cáo doanh thu tổng hợp")
print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
print("4. Thoát chương trình")
print("====================================================")

while True:
    choice = int(input("NHập lựa chọn của bạn(1-4):"))

    if choice == 1:
        print("===================== BÁO CÁO DOANH THU TỔNG HỢP =======================")
        print(f'{'tên cơ sở' :<35}| {'Doanh thu' :<20}| {'Trạng thái' :<15}')
        for i, branch in enumerate(branch_names):
            print("=" * 70)
            trang_thai = "Đạt" if target_achieved[i] else "Không đạt" 
            print(f"{branch:<35}| {daily_revenues[i]:<20}| {trang_thai:<15}")
        tong = sum(daily_revenues)
        print("=> TỔNG DOANH THU TOÀN VÙNG: {tong} VNĐ")
    
    elif choice == 2:
        max_reve = max(daily_revenues)
        min_reve = min(daily_revenues)
        max_branch = branch_names[daily_revenues.index(max_reve)]
        min_branch = branch_names[daily_revenues.index(min_reve)]

        print(f"Doanh thu lớn nhất là {max_branch}: {max_reve} VNĐ")
        print(f"Doanh thu nhỏ nhất là {min_branch}: {max_reve} VNĐ")

    elif choice == 3:
        failed_branches = []
        for i, branch in enumerate(branch_names):
            if not target_achieved[i]:
                failed_branches.append(branch)
        print("====== DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU HỌC ======")
        print("danh sách", failed_branches)

    elif choice == 4:
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt")
        break
    else:
        print("Lỗi không hợp lệ vui lòng nhập lại từ(1-4):")