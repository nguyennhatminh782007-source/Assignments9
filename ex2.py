def find_keyword_lines(file_path, keyword):
    line_numbers = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            for line_no, line in enumerate(f, start=1):
                if keyword in line:
                    line_numbers.append(line_no)
        return line_numbers
    except FileNotFoundError:
        return "Không tìm thấy file!"

