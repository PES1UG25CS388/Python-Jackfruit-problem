# Student Marks Visualization Project
# By: Peelam NagaThanuja (example)

import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Input student data
print("Enter student details")
num_students = int(input("Enter number of students: "))

data = {
    "Name": [],
    "Maths": [],
    "Science": [],
    "English": []
}

for i in range(num_students):
    print(f"\nStudent {i+1}")
    name = input("Enter name: ")
    maths = int(input("Enter Maths marks: "))
    science = int(input("Enter Science marks: "))
    english = int(input("Enter English marks: "))

    data["Name"].append(name)
    data["Maths"].append(maths)
    data["Science"].append(science)
    data["English"].append(english)

# Step 2: Create DataFrame
df = pd.DataFrame(data)

# Step 3: Display data
print("\nStudent Marks Data:")
print(df)

# Ask for student choice BEFORE plotting so pie chart is ready immediately
print("\nSelect a student to view marks distribution (type exact name):")
selected = input("Enter student name: ")

# If selected not found, use the first student and inform user
if selected not in df["Name"].values:
    print(f"'{selected}' not found — showing pie for first student: {df['Name'].iloc[0]}")
    selected = df["Name"].iloc[0]

# Step 4: Prepare bar chart (figure 1)
fig1 = plt.figure(figsize=(8,5))
ax1 = fig1.add_subplot(111)
df.plot(x="Name", y=["Maths", "Science", "English"], kind="bar", ax=ax1)
ax1.set_title("Student Marks Comparison (Bar Chart)")
ax1.set_ylabel("Marks")
ax1.set_xlabel("Students")
ax1.legend(title="Subjects")

# Step 5: Prepare line chart (figure 2)
fig2 = plt.figure(figsize=(8,5))
ax2 = fig2.add_subplot(111)
df.plot(x="Name", y=["Maths", "Science", "English"], kind="line", marker="o", ax=ax2)
ax2.set_title("Student Marks Trend (Line Chart)")
ax2.set_ylabel("Marks")
ax2.set_xlabel("Students")
ax2.legend(title="Subjects")
ax2.grid(True)

# Step 6: Prepare pie chart (figure 3) for the selected student
student_row = df[df["Name"] == selected].iloc[0]
marks = [student_row["Maths"], student_row["Science"], student_row["English"]]
subjects = ["Maths", "Science", "English"]

fig3 = plt.figure(figsize=(6,6))
ax3 = fig3.add_subplot(111)
ax3.pie(marks, labels=subjects, autopct='%1.1f%%', startangle=90)
ax3.set_title(f"{selected}'s Marks Distribution (Pie Chart)")

# Show all prepared figures at once
plt.show()
