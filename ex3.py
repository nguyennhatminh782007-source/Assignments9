def calculate_average_score(file_path):
    total_score = 0
    student_count = 0

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(',')
                    if len(parts) == 2:
                        name = parts[0]
                        score = float(parts[1])
                        total_score += score
                        student_count += 1

        if student_count == 0:
            return 0

        average = total_score / student_count
        return average
    except FileNotFoundError:
        return "Không tìm thấy file!"
    except ValueError:
        return "Lỗi định dạng dữ liệu trong file!"