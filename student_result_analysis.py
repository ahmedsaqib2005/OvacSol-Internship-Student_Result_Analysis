import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("datasets/student_marks.csv")

# Clean data
df.drop_duplicates(inplace=True)
df.fillna(0, inplace=True)

subjects = ["Math", "Physics", "English", "Computer"]

# Convert all marks to integers
for subject in subjects:
    df[subject] = df[subject].astype(int)


# Calculate Total
df["Total"] = df[subjects].sum(axis=1)

# Calculate Average
df["Average"] = df["Total"] / len(subjects)


# Grade Function

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "F"

# Create Grade Column
df["Grade"] = df["Average"].apply(calculate_grade)

# Top 3 Performing Students

top_3 = df.sort_values(
    by="Average",
    ascending=False
).head(3)

print("\nTop 3 Performing Students:")
print(top_3)

# Bottom 3 Performing Students

bottom_3 = df.sort_values(
    by="Average",
    ascending=True
).head(3)

print("\nBottom 3 Performing Students:")
print(bottom_3)

# Subject Average Analysis

subjects = ["Math", "Physics", "English", "Computer"]

subject_average = df[subjects].mean()

print("\n===== Subject Average Scores =====")
print(subject_average)


highest_subject = subject_average.idxmax()
highest_score = subject_average.max()

lowest_subject = subject_average.idxmin()
lowest_score = subject_average.min()


print("\nHighest Average Subject:")
print(highest_subject, "=", highest_score)


print("\nLowest Average Subject:")
print(lowest_subject, "=", lowest_score)

# Bar Chart - Average Marks per Subject

subjects = ["Math", "Physics", "English", "Computer"]

subject_average = df[subjects].mean()

plt.figure(figsize=(8,5))

plt.bar(
    subject_average.index,
    subject_average.values
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.show()

# Histogram - Overall Score Distribution


plt.figure(figsize=(8,5))

plt.hist(
    df["Total"],
    bins=5
)

plt.title("Overall Score Distribution")
plt.xlabel("Total Marks")
plt.ylabel("Number of Students")

plt.show()

# Pie Chart - Grade Distribution


grade_count = df["Grade"].value_counts()

plt.figure(figsize=(7,7))

plt.pie(
    grade_count.values,
    labels=grade_count.index,
    autopct="%1.1f%%"
)

plt.title("Grade Distribution")

plt.show()

# Performance Insights Report


print("\n===== Performance Insights =====")

# Class Average
class_average = df["Average"].mean()

print("Class Average:", round(class_average, 2))


# Highest Performer
highest_student = df.loc[df["Average"].idxmax()]

print("\nHighest Performing Student:")
print("Name:", highest_student["Name"])
print("Average:", highest_student["Average"])
print("Grade:", highest_student["Grade"])


# Lowest Performer
lowest_student = df.loc[df["Average"].idxmin()]

print("\nLowest Performing Student:")
print("Name:", lowest_student["Name"])
print("Average:", lowest_student["Average"])
print("Grade:", lowest_student["Grade"])


# Grade Count

print("\nGrade Distribution:")
print(df["Grade"].value_counts())


# Subject Performance

subjects = ["Math", "Physics", "English", "Computer"]

subject_average = df[subjects].mean()

print("\nBest Performing Subject:")
print(
    subject_average.idxmax(),
    "=",
    round(subject_average.max(),2)
)


print("\nWeakest Performing Subject:")
print(
    subject_average.idxmin(),
    "=",
    round(subject_average.min(),2)
)

# Save Final Analysis Output


df.to_csv(
    "result_analysis_output.csv",
    index=False
)

print("\nFinal analysis file saved successfully!")

print("\n===== Student Results =====")
print(df[["Name", "Total", "Average", "Grade"]])

