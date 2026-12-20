import csv
import json

students = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        marks = [
            int(row["Python"]),
            int(row["Maths"]),
            int(row["English"])
        ]

        total = sum(marks)
        average = total / 3

        if average >= 90:
            grade = "A"
        elif average >= 80:
            grade = "B"
        elif average >= 70:
            grade = "C"
        else:
            grade = "D"

        students.append({
            "Roll_No": row["Roll_No"],
            "Name": row["Name"],
            "Total": total,
            "Average": average,
            "Grade": grade
        })

with open("25MVCSDR0358.json", "r") as file:
    extra_data = json.load(file)

result = {
    "College_Details": extra_data,
    "Student_Results": students
}

with open("final_results.json", "w") as file:
    json.dump(result, file, indent=4)

print("Student records processed successfully!")
print(json.dumps(result, indent=4))