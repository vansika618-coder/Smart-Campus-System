import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# ─────────────────────────────────────────────
# USER-DEFINED EXCEPTION (Module 7)
# ─────────────────────────────────────────────
class MissingFileOrFolderError(Exception):
    """Raised when a required file or folder is missing."""
    pass
# ─────────────────────────────────────────────
# MODULE 1: Student Registration & Grade Evaluation
# ─────────────────────────────────────────────
def student_registration():
    print("\n" + "="*50)
    print("       MODULE 1: Student Registration")
    print("="*50)
    student_name = input("Enter student name: ")
    score = float(input("Enter exam score (0-100): "))
    if score >= 90 and score <= 100:
        grade = "A"
        remark = "Excellent"
    elif score >= 75:
        grade = "B"
        remark = "Very Good"
    elif score >= 60:
        grade = "C"
        remark = "Good"
    elif score >= 40:
        grade = "D"
        remark = "Average"
    else:
        grade = "F"
        remark = "Needs Improvement"
    print("\n--- Student Report ---")
    print("Name  :", student_name)
    print("Score :", score)
    print("Grade :", grade)
    print("Remark:", remark)
    return {"name": student_name, "score": score, "grade": grade, "remark": remark}
# ─────────────────────────────────────────────
# MODULE 2: Course Enrollment Management
# ─────────────────────────────────────────────
def course_enrollment():
    print("\n" + "="*50)
    print("    MODULE 2: Course Enrollment Management")
    print("="*50)
    courses = []
    max_courses = 5
    while True:
        if len(courses) >= max_courses:
            print("Maximum course limit (5) reached!")
            break
        course_name = input("Enter course name (or 'done' to finish): ")
        if course_name.lower() == "done":
            break
        credits = input("Enter credit value: ")
        if not credits.isdigit():
            print("Invalid credit value! Skipping entry...")
            continue
        credits = int(credits)
        if credits <= 0:
            print("Credit must be positive! Skipping entry...")
            continue
        courses.append((course_name, credits))
        print(f"Course '{course_name}' with {credits} credits added.")
    print("\n--- Enrollment Report ---")
    for course, credit in courses:
        print(f"  Course: {course}, Credits: {credit}")
    print("Total courses enrolled:", len(courses))
    return courses
# ─────────────────────────────────────────────
# MODULE 3: Student Record Data Management
# ─────────────────────────────────────────────
def student_records():
    print("\n" + "="*50)
    print("   MODULE 3: Student Record Data Management")
    print("="*50)
    students = []
    students.append({"name": "Priya",  "age": 20, "grades": [85, 90, 78]})
    students.append({"name": "Rahul",  "age": 21, "grades": [72, 88, 91]})
    students.append({"name": "Anita",  "age": 19, "grades": [95, 89, 92]})
    print("=== Student Records ===")
    for student in students:
        print("Name  :", student["name"])
        print("Age   :", student["age"])
        print("Grades:", student["grades"])
        print("-" * 25)
    # Set operations for event participation
    event_A = {"Priya", "Rahul", "Anita", "Kiran"}
    event_B = {"Rahul", "Anita", "Sneha"}
    print("\n=== Event Participation Analysis ===")
    print("Common Participants    :", event_A & event_B)
    print("All Participants       :", event_A | event_B)
    print("Only Event A Participants:", event_A - event_B)
    return students
# ─────────────────────────────────────────────
# MODULE 4: Sorting and Searching Student IDs
# ─────────────────────────────────────────────
def sorting_searching():
    print("\n" + "="*50)
    print("   MODULE 4: Sorting & Searching Student IDs")
    print("="*50)
    student_ids = [105, 102, 110, 108, 101, 115]
    print("Original IDs:", student_ids)
    # Bubble Sort
    ids_bubble = student_ids[:]
    n = len(ids_bubble)
    for i in range(n):
        for j in range(0, n - i - 1):
            if ids_bubble[j] > ids_bubble[j + 1]:
                ids_bubble[j], ids_bubble[j + 1] = ids_bubble[j + 1], ids_bubble[j]
    print("Sorted IDs (Bubble Sort)   :", ids_bubble)
    # Selection Sort
    ids_selection = student_ids[:]
    n = len(ids_selection)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if ids_selection[j] < ids_selection[min_index]:
                min_index = j
        ids_selection[i], ids_selection[min_index] = ids_selection[min_index], ids_selection[i]
    print("Sorted IDs (Selection Sort):", ids_selection)
    target = int(input("\nEnter Student ID to search: "))
    # Linear Search
    found = -1
    for i in range(len(ids_bubble)):
        if ids_bubble[i] == target:
            found = i
            break
    if found != -1:
        print(f"Linear Search : ID {target} found at index {found}")
    else:
        print(f"Linear Search : ID {target} not found")
    # Binary Search
    low, high, found = 0, len(ids_bubble) - 1, -1
    while low <= high:
        mid = (low + high) // 2
        if ids_bubble[mid] == target:
            found = mid
            break
        elif ids_bubble[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    if found != -1:
        print(f"Binary Search : ID {target} found at index {found}")
    else:
        print(f"Binary Search : ID {target} not found")
# ─────────────────────────────────────────────
# MODULE 5: Fee Calculation using Functions
# ─────────────────────────────────────────────
def calculate_fee(tuition_fee, hostel_fee=0, transportation_fee=0):
    return tuition_fee + hostel_fee + transportation_fee
def fee_calculation():
    print("\n" + "="*50)
    print("     MODULE 5: Student Fee Calculation")
    print("="*50)
    tuition      = float(input("Enter tuition fee     : "))
    hostel       = float(input("Enter hostel fee (0 if N/A): "))
    transport    = float(input("Enter transport fee (0 if N/A): "))
    total = calculate_fee(tuition, hostel, transport)
    print("\n--- Fee Summary ---")
    print(f"  Tuition Fee      : ₹{tuition:.2f}")
    print(f"  Hostel Fee       : ₹{hostel:.2f}")
    print(f"  Transportation   : ₹{transport:.2f}")
    print(f"  Total Fee        : ₹{total:.2f}")
# ─────────────────────────────────────────────
# MODULE 6: File Handling for Academic Records
# ─────────────────────────────────────────────
def file_handling():
    print("\n" + "="*50)
    print("   MODULE 6: File Handling – Academic Records")
    print("="*50)
    filename = "student_records.txt"
    with open(filename, "w") as file:
        file.write("ID,Name,Marks\n")
        file.write("101,Arjun,85\n")
        file.write("102,Meera,92\n")
        file.write("103,Ravi,76\n")
        file.write("104,Anita,89\n")
    print(f"Records written to '{filename}' successfully.")
    print("\nReading stored records:")
    with open(filename, "r") as file:
        records = file.readlines()
        for record in records:
            print(" ", record.strip())
    print("\nGenerating Report:")
    total_students = 0
    total_marks    = 0
    highest_marks  = -1
    top_student    = ""
    for record in records[1:]:
        parts = record.strip().split(",")
        marks = int(parts[2])
        total_students += 1
        total_marks    += marks
        if marks > highest_marks:
            highest_marks = marks
            top_student   = parts[1]
    print(f"  Total Students : {total_students}")
    print(f"  Average Marks  : {total_marks / total_students:.2f}")
    print(f"  Top Student    : {top_student} with {highest_marks} marks")
# ─────────────────────────────────────────────
# MODULE 7: Directory Scanning with Exception Handling
# ─────────────────────────────────────────────
def scan_directory(path):
    try:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Invalid directory path: {path}")
        print(f"\nScanning directory: {path}\n")
        for root, dirs, files in os.walk(path):
            level  = root.replace(path, "").count(os.sep)
            indent = " " * 4 * level
            print(f"{indent}{os.path.basename(root)}/")
            sub_indent = " " * 4 * (level + 1)
            for f in files:
                print(f"{sub_indent}{f}")
            if not files and not dirs:
                raise MissingFileOrFolderError(f"Empty folder detected: {root}")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except MissingFileOrFolderError as e:
        print(f"Custom Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")
def directory_scanning():
    print("\n" + "="*50)
    print("    MODULE 7: Directory Scanning")
    print("="*50)
    path = input("Enter directory path to scan: ")
    scan_directory(path)
# ─────────────────────────────────────────────
# MODULE 8: Performance Analytics (NumPy, Pandas, Matplotlib)
# ─────────────────────────────────────────────
def create_sample_csv():
    """Creates a sample CSV if not already present."""
    filename = "student_performance.csv"
    if not os.path.exists(filename):
        data = {
            "Name"    : ["Priya", "Rahul", "Anita", "Kiran", "Sneha"],
            "Math"    : [85, 72, 95, 60, 78],
            "Science" : [90, 88, 89, 74, 82],
            "English" : [78, 91, 92, 65, 88],
        }
        pd.DataFrame(data).to_csv(filename, index=False)
        print(f"Sample CSV '{filename}' created.")
    return filename
def performance_analytics():
    print("\n" + "="*50)
    print("   MODULE 8: Performance Analytics")
    print("="*50)
    filename = create_sample_csv()
    try:
        df = pd.read_csv(filename)
        print("\n--- Raw Data ---")
        print(df.to_string(index=False))
        print("\n--- Statistical Summary ---")
        print(df.describe().to_string())
        scores       = df[["Math", "Science", "English"]].to_numpy()
        mean_scores  = np.mean(scores,  axis=0)
        median_scores= np.median(scores,axis=0)
        std_scores   = np.std(scores,   axis=0)
        print("\n--- NumPy Analysis ---")
        print(f"Mean   (Math, Science, English): {mean_scores}")
        print(f"Median (Math, Science, English): {median_scores}")
        print(f"Std Dev(Math, Science, English): {std_scores}")
        print("\n--- Top Performers ---")
        print("Math    :", df.loc[df["Math"].idxmax(),    "Name"])
        print("Science :", df.loc[df["Science"].idxmax(), "Name"])
        print("English :", df.loc[df["English"].idxmax(), "Name"])
        # Bar chart – average scores
        subjects = ["Math", "Science", "English"]
        plt.figure(figsize=(6, 4))
        plt.bar(subjects, mean_scores, color=["steelblue", "seagreen", "darkorange"])
        plt.title("Average Scores per Subject")
        plt.xlabel("Subjects")
        plt.ylabel("Average Score")
        plt.tight_layout()
        plt.savefig("avg_scores.png")
        plt.show()
        print("Chart saved as 'avg_scores.png'")
        # Student-wise comparison
        df.plot(x="Name", y=["Math", "Science", "English"], kind="bar", figsize=(8, 5))
        plt.title("Student Performance Comparison")
        plt.ylabel("Scores")
        plt.tight_layout()
        plt.savefig("student_comparison.png")
        plt.show()
        print("Chart saved as 'student_comparison.png'")
    except FileNotFoundError:
        print("Error: CSV file not found.")
    except Exception as e:
        print(f"Unexpected Error: {e}")
# ─────────────────────────────────────────────
# MAIN DASHBOARD
# ─────────────────────────────────────────────
def main():
    print("\n" + "#"*50)
    print("#   SMART CAMPUS INFORMATION SYSTEM          #")
    print("#   Dayananda Sagar College of Engineering   #")
    print("#"*50)
    while True:
        print("\n========== MAIN MENU ==========")
        print(" 1. Student Registration & Grade Evaluation")
        print(" 2. Course Enrollment Management")
        print(" 3. Student Record Data Management")
        print(" 4. Sorting & Searching Student IDs")
        print(" 5. Student Fee Calculation")
        print(" 6. File Handling – Academic Records")
        print(" 7. Directory Scanning")
        print(" 8. Performance Analytics")
        print(" 9. Run All Modules (Demo)")
        print(" 0. Exit")
        print("================================")
        choice = input("Enter your choice: ").strip()
        if   choice == "1": student_registration()
        elif choice == "2": course_enrollment()
        elif choice == "3": student_records()
        elif choice == "4": sorting_searching()
        elif choice == "5": fee_calculation()
        elif choice == "6": file_handling()
        elif choice == "7": directory_scanning()
        elif choice == "8": performance_analytics()
        elif choice == "9":
            print("\n>>> Running all modules in demo mode <<<")
            student_records()
            sorting_searching()
            file_handling()
            performance_analytics()
            print("\n[Modules requiring live input (1,2,5,7) skipped in demo mode]")
        elif choice == "0":
            print("\nExiting Smart Campus Information System. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter a number from 0 to 9.")
if __name__ == "__main__":
    main()
