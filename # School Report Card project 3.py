

student_name = "Alice Johnson"
class_name = "10-B"
roll_number = "42"
subjects = ["Mathematics", "English", "Science", "History", "Physical Education"]
marks = [92, 88, 85, 90, 87]

# Display school report card
print("=" * 60)
print("SCHOOL REPORT CARD")
print("=" * 60) 
print(f"Student Name:     {student_name}")
print(f"Class:            {class_name}")
print(f"Roll Number:      {roll_number}")     
print("-" * 60)
print("Subjects and Marks:")
for i, subject in enumerate(subjects):
    print(f"  {i+1}. {subject:25} - {marks[i]} marks")
print("=" * 60)
total_marks = sum(marks)
average_marks = total_marks / len(marks)
print(f"Total Marks:      {total_marks}")       
print(f"Average Marks:    {average_marks:.2f}")
print("=" * 60)