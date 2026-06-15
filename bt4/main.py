from data import students
from reports import report_generator
from utils import string_utils,random_utils
while True:
    try:
        decision = int(input("""===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====
1. Xem danh sách sinh viên và điểm trung bình
2. Chuẩn hóa tên sinh viên
3. Sinh mã bài tập ngẫu nhiên
4. Xuất báo cáo học tập
5. Thoát chương trình
====================================================
Chọn chức năng (1-5):  """))
    except ValueError:
        print("Lựa chọn không hợp lệ, chỉ chọn 1 - 5")
    else:
        match decision:
            case 1:
                report_generator.display_student_scores(students.student_records)
            case 2:
                string_utils.normalize_student_names(students.student_records)
            case 3:
                random_utils.generate_assignment_code()
            case 4:
                report_generator.export_learning_report(students.student_records)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ, chỉ chọn 1 - 5")
'''
Cách giải quyết những bẫy dữ liệu được đưa ra:
Bẫy 1 — Danh sách sinh viên rỗng
Nếu student_records rỗng, các chức năng 1, 2, 4 phải hiển thị:
Hệ thống chưa có dữ liệu sinh viên.

Không được để chương trình lỗi do chia cho 0 hoặc duyệt dữ liệu rỗng.
    sử dụng len để kiểm tra xem list có bằng 0 không nếu có hiển thị chưa có dữ liệu

Bẫy 2 — Danh sách điểm rỗng
Nếu một sinh viên có trường "scores": [], hàm calculate_average(scores) phải trả về 0.

Ví dụ:

{
    "student_id": "SV004",
    "name": "Phạm Văn D",
    "scores": []
}
Kết quả:

[SV004] Phạm Văn D | Điểm: [] | ĐTB: 0.00 - Yếu
Bẫy 3 — Dữ liệu điểm không hợp lệ
Nếu trong danh sách điểm có giá trị không phải số, ví dụ:

"scores": [8.0, "chín", 7.5]
Hệ thống phải bỏ qua giá trị không hợp lệ khi tính điểm trung bình.

Nếu toàn bộ điểm đều không hợp lệ, ĐTB được tính là 0.
sử dụng len để kiểm tra độ dài của list trong key scores nếu bằng 0 thì cài tổng điểm bằng 0
sử dụng try-except với những lỗi type error và index error để kiểm tra xem có thiếu điểm hoặc có viết điểm bằng chữ hay không trong phép tính tổng điểm
nếu mắc phải dùng continue để bỏ qua lần lặp

Bẫy 4 — Người dùng chọn sai chức năng
Nếu người dùng nhập chức năng ngoài khoảng 1-5, ví dụ:

9

Hệ thống hiển thị:

Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.
Nếu người dùng nhập chữ:

abc

Hệ thống cũng không được bị lỗi.
ép kiểu dũ liệu là int cho biến chọn menu
dùng try-except với lỗi value error để bắt lỗi chữ và bỏ trống, những trường hợp còn lại trường hợp case _ trong match -case sẽ giải quyết 
'''