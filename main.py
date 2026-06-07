grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


# ================= HÀM PHỤ =================

# Tính điểm trung bình
def avg_sc(student):
    return (student["info"][0] + student["info"][1]) / 2


# Tìm học sinh, trả về index
def find_student(student_id, book):
    for index, student in enumerate(book):
        if student["id"] == student_id:
            return index
    return -1


# ================= CHỨC NĂNG 1 =================

def display_book(book):
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    print(
        f"{'MÃ SV':<10} | {'TÊN HỌC SINH':<25} | {'TOÁN':<10} | {'ANH':<10} | {'ĐTB'}"
    )

    print("-" * 80)

    for student in book:
        avg = avg_sc(student)

        print(
            f"{student['id']:<10} | "
            f"{student['name']:<25} | "
            f"{student['info'][0]:<10} | "
            f"{student['info'][1]:<10} | "
            f"{avg:.2f}"
        )

    print("-" * 80)


# ================= CHỨC NĂNG 2 =================

def new_student(book):
    student_id = input(
        "Nhập mã học sinh mới: "
    ).strip().upper()

    if find_student(student_id, book) != -1:
        print(
            f"Lỗi: Mã học sinh {student_id} đã tồn tại!"
        )
        return

    name = input(
        "Nhập tên học sinh: "
    ).strip().title()

    if not all(word.isalpha() for word in name.split()):
        print("Tên chỉ được chứa chữ cái!")
        return

    try:
        math_score = float(input("Nhập điểm Toán: "))
        english_score = float(input("Nhập điểm Anh: "))

        if not (0 <= math_score <= 10):
            print("Điểm Toán không hợp lệ!")
            return

        if not (0 <= english_score <= 10):
            print("Điểm Anh không hợp lệ!")
            return

    except ValueError:
        print("Điểm phải là số!")
        return

    new_data = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }

    book.append(new_data)

    print(
        f"Thành công: Đã thêm học sinh {student_id} vào hệ thống!"
    )


# ================= CHỨC NĂNG 3 =================

def update_scores(book):
    student_id = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    index = find_student(student_id, book)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    try:
        math_score = float(
            input("Nhập điểm Toán mới: ")
        )

        english_score = float(
            input("Nhập điểm Anh mới: ")
        )

        if not (0 <= math_score <= 10):
            print("Điểm Toán không hợp lệ!")
            return

        if not (0 <= english_score <= 10):
            print("Điểm Anh không hợp lệ!")
            return

    except ValueError:
        print("Điểm phải là số!")
        return

    # Tuple là immutable nên phải tạo tuple mới
    book[index]["info"] = (
        math_score,
        english_score
    )

    print(
        f"Thành công: Đã cập nhật điểm cho học sinh {student_id}!"
    )


# ================= CHỨC NĂNG 4 =================

def delete_student(book):
    student_id = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    index = find_student(student_id, book)

    if index == -1:
        print("Không tìm thấy học sinh!")
        return

    del book[index]

    print(
        f"Thành công: Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!"
    )


# ================= MAIN =================

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")

        user_choice = input(
            "Chọn chức năng (1-5): "
        )

        match user_choice:
            case "1":
                display_book(grade_book)

            case "2":
                new_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()