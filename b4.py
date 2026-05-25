so_phieu = int(input("Nhập số lượng phiếu đăng ký: "))

if so_phieu <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    for i in range(so_phieu):
        phieu = input(f"Nhập phiếu {i+1}: ")
        parts = [p.strip() for p in phieu.split("|")]
        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue
        name = parts[0]
        course = parts[1]
        student_id = parts[2]
        email = parts[3]
        name = " ".join(word.capitalize() for word in name.strip().split())
        course = " ".join(word.capitalize() for word in course.strip().split())
        student_id = student_id.strip().upper()
        email = email.strip().lower()
        if len(student_id) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue
        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue
        confirm_code = student_id + "_" + course.upper().replace(" ", "-")
        print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", name)
        print("Khóa học:", course)
        print("Mã học viên:", student_id)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)
