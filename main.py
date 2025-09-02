import os

def read_student_data(filename):
    students = []
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' not found.")
        return students
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
            if not lines:
                print("Error: Input file is empty.")
                return students
            for line_num, line in enumerate(lines, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) != 4:
                    print(f"Warning: Missing fields in record at line {line_num}: {line}")
                    continue
                student_id, name, course, mark_str = parts
                try:
                    mark = int(mark_str)
                    if mark < 0 or mark > 100:
                        print(f"Warning: Invalid mark '{mark}' for student {student_id} at line {line_num}. Skipping record.")
                        continue
                except ValueError:
                    print(f"Warning: Non-integer mark '{mark_str}' for student {student_id} at line {line_num}. Skipping record.")
                    continue
                students.append({
                    'StudentID': student_id,
                    'Name': name,
                    'Course': course,
                    'Mark': mark
                })
    except Exception as e:
        print(f"Error reading file: {e}")
    return students

def mark_to_grade(mark):
    if 75 <= mark <= 100:
        return 'A'
    elif 65 <= mark <= 74:
        return 'B'
    elif 50 <= mark <= 64:
        return 'C'
    else:
        return 'F'

def calculate_statistics(students):
    if not students:
        return None
    total = len(students)
    pass_count = sum(1 for s in students if s['Mark'] >= 50)
    fail_count = total - pass_count
    marks = [s['Mark'] for s in students]
    average = sum(marks) / total
    highest = max(marks)
    lowest = min(marks)
    pass_percent = (pass_count / total) * 100
    fail_percent = (fail_count / total) * 100
    return {
        'total': total,
        'pass_count': pass_count,
        'fail_count': fail_count,
        'average': average,
        'highest': highest,
        'lowest': lowest,
        'pass_percent': pass_percent,
        'fail_percent': fail_percent
    }

def write_results(filename, students, stats):
    try:
        with open(filename, 'w') as file:
            file.write("StudentID,Name,Course,Mark,Grade\n")
            for s in students:
                grade = mark_to_grade(s['Mark'])
                file.write(f"{s['StudentID']},{s['Name']},{s['Course']},{s['Mark']},{grade}\n")
            file.write("\n")
            file.write(f"Total Students: {stats['total']}\n")
            file.write(f"Pass Count: {stats['pass_count']} ({stats['pass_percent']:.2f}%)\n")
            file.write(f"Fail Count: {stats['fail_count']} ({stats['fail_percent']:.2f}%)\n")
            file.write(f"Average Mark: {stats['average']:.2f}\n")
            file.write(f"Highest Mark: {stats['highest']}\n")
            file.write(f"Lowest Mark: {stats['lowest']}\n")
    except Exception as e:
        print(f"Error writing results: {e}")

def recursive_search(students, student_id, index=0):
    if index >= len(students):
        return None
    if students[index]['StudentID'] == student_id:
        return students[index]
    return recursive_search(students, student_id, index + 1)

def main():
    input_file = 'students.txt'
    output_file = 'results.txt'

    students = read_student_data(input_file)
    if not students:
        print("No valid student records to process.")
        return

    stats = calculate_statistics(students)
    if stats is None:
        print("No statistics to display.")
        return

    write_results(output_file, students, stats)

    print(f"Results written to {output_file}")
    print(f"Pass Percentage: {stats['pass_percent']:.2f}%")
    print(f"Fail Percentage: {stats['fail_percent']:.2f}%")
    print(f"Average Mark: {stats['average']:.2f}")
    print(f"Highest Mark: {stats['highest']}")
    print(f"Lowest Mark: {stats['lowest']}")

    # Example recursive search usage
    search_id = input("Enter StudentID to search: ").strip()
    result = recursive_search(students, search_id)
    if result:
        grade = mark_to_grade(result['Mark'])
        print(f"Student found: {result['StudentID']}, {result['Name']}, {result['Course']}, Mark: {result['Mark']}, Grade: {grade}")
    else:
        print("Student not found.")

if __name__ == "__main__":
    main()
