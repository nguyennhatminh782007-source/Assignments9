def count_non_empty_lines(file_path):
    count = 0
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    count += 1
        return count
    except FileNotFoundError:
        return "Không tìm thấy file!"

