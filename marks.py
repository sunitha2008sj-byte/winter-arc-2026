def calculate_grade(avg):
    if avg >= 90:
        return "A"
    if avg >= 75:
        return "B"
    if avg >= 60:
        return "C"
    return "D"

def main():
    marks = [82, 76, 91, 68, 85]
    average = sum(marks) / len(marks)
    grade = calculate_grade(average)
    print("Marks:", marks)
    print(f"Average: {average:.2f} | Grade: {grade}")

if __name__ == "__main__":
    main()
