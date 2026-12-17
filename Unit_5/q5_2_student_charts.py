# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 5 | Question: 5.2
# Student performance charts using Pandas and Matplotlib
import random
import pandas as pd
import matplotlib
matplotlib.use("Agg")                    # window nahi kholega, seedha file save karega
import matplotlib.pyplot as plt

random.seed(1)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# 24 students ke random marks
rows = []
for i in range(1, 25):
    row = {"Student": "Student" + str(i)}
    for sub in subjects:
        row[sub] = random.randint(35, 99)
    rows.append(row)
df = pd.DataFrame(rows)

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(get_grade)
df.to_csv("student_data.csv", index=False)

averages = df[subjects].mean()
print("Subject averages:\n", averages)

# (a) Bar chart
plt.figure(figsize=(8, 5))
bars = plt.bar(subjects, averages, color=["red", "blue", "green", "orange", "purple"], label="Average marks")
for b in bars:
    plt.text(b.get_x() + 0.3, b.get_height() + 0.5, round(b.get_height(), 1))   # value label
plt.title("Average Marks per Subject")
plt.xlabel("Subject")
plt.ylabel("Marks")
plt.grid(axis="y")
plt.legend()
plt.savefig("bar_chart.png", dpi=300)
plt.close()

# (b) Pie chart (pehla slice bahar nikla hua)
counts = df["Grade"].value_counts()
explode = [0.1] + [0] * (len(counts) - 1)
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode)
plt.title("Grade Distribution")
plt.legend(counts.index)
plt.savefig("pie_chart.png", dpi=300)
plt.close()

# (c) Histogram
plt.figure(figsize=(8, 5))
plt.hist(df["Percentage"], bins=8, color="teal", edgecolor="black", label="Students")
plt.title("Distribution of Percentages")
plt.xlabel("Percentage")
plt.ylabel("Number of students")
plt.grid(True)
plt.legend()
plt.savefig("histogram.png", dpi=300)
plt.close()

print("Charts saved: bar_chart.png, pie_chart.png, histogram.png")
