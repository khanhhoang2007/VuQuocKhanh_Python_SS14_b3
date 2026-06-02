# Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output các hàm
# Hàm display_menu()
# Input: Không có
# Output: Không có (None)
# Chức năng: Hiển thị menu chức năng.
# Hàm validate_score(score_input)
# Input:
# score_input (str)
# Output:
# True: nếu điểm hợp lệ (0 → 10)
# False: nếu không hợp lệ
# Kiểu trả về: bool
# Chức năng: Kiểm tra dữ liệu điểm trước khi chuyển sang kiểu số thực.
# Hàm find_student_by_id(student_list, student_id)
# Input:
# student_list (list)
# student_id (str)
# Output:
# Index của học viên nếu tìm thấy
# -1 nếu không tìm thấy
# Kiểu trả về: int
# Chức năng: Tìm kiếm học viên theo mã.
# Hàm display_students(student_list)
# Input:
# student_list (list)
# Output: Không có (None)
# Chức năng: Hiển thị danh sách học viên.
# Hàm add_student(student_list)
# Input:
# student_list (list)
# Output: Không có (None)
# Chức năng: Thêm học viên mới vào danh sách.
# Hàm update_score(student_list)
# Input:
# student_list (list)
# Output: Không có (None)
# Chức năng: Cập nhật điểm của học viên.
# Hàm get_rank(average_score)
# Input:
# average_score (float)
# Output:
# "Giỏi"
# "Khá"
# "Trung bình"
# "Yếu"
# Kiểu trả về: str
# Chức năng: Xếp loại học lực.
# Hàm evaluate_students(student_list)
# Input:
# student_list (list)
# Output: Không có (None)
# Chức năng: Tính điểm trung bình và xếp loại toàn bộ học viên.
# 2. Đề xuất giải pháp
# Việc chia chương trình thành nhiều hàm nhỏ mang lại các lợi ích:
# Dễ đọc và dễ bảo trì.
# Dễ tìm lỗi khi chương trình gặp sự cố.
# Có thể tái sử dụng mã nguồn nhiều lần.
# Mỗi hàm chỉ đảm nhiệm một nhiệm vụ duy nhất (Single Responsibility Principle).
# Dễ mở rộng thêm tính năng trong tương lai.
# Giảm tình trạng "Spaghetti Code" khi toàn bộ logic nằm trong một vòng lặp lớn.
# Code hoàn chỉnh:
students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0,
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5,
    },
]


def display_menu():
    """Hiển thị menu chương trình"""
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")


def validate_score(score_input):
    """
    Kiểm tra điểm hợp lệ.
    Trả về True nếu là số từ 0 đến 10.
    """
    try:
        score = float(score_input)

        if 0 <= score <= 10:
            return True

        return False

    except ValueError:
        return False


def input_score(subject):
    """Nhập điểm và kiểm tra hợp lệ"""
    while True:
        score = input(f"Nhập điểm {subject}: ")

        if validate_score(score):
            return float(score)

        print("Điểm không hợp lệ, phải là số từ 0 đến 10")


def find_student_by_id(student_list, student_id):
    """
    Tìm học viên theo mã.
    Trả về index nếu tìm thấy.
    Trả về -1 nếu không tìm thấy.
    """
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index

    return -1


def display_students(student_list):
    """Hiển thị danh sách học viên"""

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for index, student in enumerate(student_list, start=1):
        print(
            f"{index}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


def add_student(student_list):
    """Thêm học viên mới"""

    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()

        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip().title()

        if name:
            break

        print("Tên học viên không được để trống!")

    math_score = input_score("Toán")
    english_score = input_score("Anh")

    student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score,
    }

    student_list.append(student)

    print("Thêm học viên thành công!")


def update_score(student_list):
    """Cập nhật điểm theo mã học viên"""

    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()

    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    print("Nhập điểm mới:")

    math_score = input_score("Toán")
    english_score = input_score("Anh")

    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score

    print("Cập nhật điểm thành công!")


def get_rank(average_score):
    """
    Xếp loại học lực.
    Trả về chuỗi xếp loại.
    """

    if average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def evaluate_students(student_list):
    """Đánh giá học lực toàn bộ học viên"""

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:
        average = (student["math_score"] + student["english_score"]) / 2

        rank = get_rank(average)

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {rank}"
        )


while True:
    display_menu()

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        display_students(students)

    elif choice == "2":
        add_student(students)

    elif choice == "3":
        update_score(students)

    elif choice == "4":
        evaluate_students(students)

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
