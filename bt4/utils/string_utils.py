def normalize_student_names(records):
    print("--- CHUẨN HÓA TÊN SINH VIÊN ---")
    for i in records:
        raw_name = i["name"].split()
        clean_name = " ".join(raw_name).title()
        i["name"] = clean_name
        print(f"{i["student_id"]}: {i["name"]}")