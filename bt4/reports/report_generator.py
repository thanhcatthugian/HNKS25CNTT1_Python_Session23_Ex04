from utils import score_utils
import datetime
def display_student_scores(records):
    if len(records)==0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
    else:
        count = 1
        count_invailid = 0
        print("--- DANH SÁCH ĐIỂM SINH VIÊN ---")
        for i in records:
            if len(i["scores"]) == 0:
                total_score = 0
            else:
                try:
                    total_score = i["scores"][0]+i["scores"][1]+i["scores"][2]
                except (TypeError,IndexError):
                    total_score = 0
            if score_utils.calculate_average(total_score) >=8.0:
                ranking = "Giỏi"
            elif score_utils.calculate_average(total_score) >=6.5 and score_utils.calculate_average(total_score) <8.0:
                ranking = "Khá"
            elif score_utils.calculate_average(total_score) >=5 and score_utils.calculate_average(total_score) <6.5:
                ranking = "Trung bình"
            else:
                ranking = "Yếu"
            print(f"{count}. [{i["student_id"]}] {i["name"]:<15} | Điểm: {i["scores"]} | ĐTB: {score_utils.calculate_average(total_score)} - {ranking}")
            count+=1
def export_learning_report(records):
    if len(records)==0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
    else:
        count_non_qualify = 0
        count_qualify = 0
        print("--- XUẤT BÁO CÁO HỌC TẬP ---")
        for i in records:
            total_score = i["scores"][0]+i["scores"][1]+i["scores"][2]
            if score_utils.calculate_average(total_score) >=5.0:
                count_qualify+=1
            else:
                count_non_qualify +=1
        print(f"Tổng số sinh viên: {len(records)}\n"
            f"Số sinh viên đạt yêu cầu: {count_qualify}\n"
            f"Số sinh viên cần cải thiện: {count_non_qualify}\n"
            ">> Đã xuất báo cáo ra file learning_report.txt.\n"
            )
        reports = ("--- XUẤT BÁO CÁO HỌC TẬP ---\n"
                f"Tổng số sinh viên: {len(records)}\n"
            f"Số sinh viên đạt yêu cầu: {count_qualify}\n"
            f"Số sinh viên cần cải thiện: {count_non_qualify}\n"
            f"Thời gian báo cáo: {datetime.datetime.now()}")
        with open("learning_report.txt", "w", encoding="utf-8") as student_report_information:
                student_report_information.write(reports)
    
