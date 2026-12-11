# Week 1.3, Additional work: CSV handling
import csv
# Rewrite the code for average grade task in `session2/task3/2_average_grade/` 
# using `csv.DictReader` to read the data and `csv.DictWriter()` to write to file.

# You need to `import csv` to use `csv.DictReader` and `csv.DictWriter()`.
subjects = ["Mathematics", "Science", "History"]
# Read the data using csv.DictReader
with open("student_data.csv", newline="") as infile:
    reader = csv.DictReader(infile)
    students = list(reader)

# Calculate each student's average grade
result = []
for student in students:
    # DictReader values are strings, so convert to integer before calculating
    total = sum(int(student[subject]) for subject in subjects)
    average = total / len(subjects)
    result.append({
        "ID" : student["ID"],
        "Name" : student ["Name"],
        "Average" : round(average,2),
    })

# Write the results using csv.DictWriter
with open("average_grades.csv","w",newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames = ["ID", "Name", "Average"])
    writer.writeheader()
    writer.writerows(result)

print("Average grades written to average_grades.csv")    