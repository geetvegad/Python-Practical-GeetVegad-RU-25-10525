# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 4 | Question: 4.2
# CSV to JSON, XML and HTML
import csv
import json
import xml.etree.ElementTree as ET

# Step 1: CSV file banao
rows = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 82, "Pass"],
    [2, "Meera", "ECE", 74, "Pass"],
    [3, "Rohan", "CSE", 45, "Fail"],
    [4, "Sneha", "ME", 91, "Pass"],
    [5, "Kabir", "ECE", 58, "Fail"],
    [6, "Isha", "CSE", 67, "Pass"],
    [7, "Dev", "ME", 39, "Fail"],
    [8, "Anaya", "CSE", 88, "Pass"],
    [9, "Vihaan", "ECE", 63, "Pass"],
    [10, "Riya", "ME", 77, "Pass"],
]
with open("students.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(rows)

# Step 2: CSV padho
students = []
with open("students.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["Score"] = int(row["Score"])     # string ko number banao
        students.append(row)

# Step 3: statistics
scores = [s["Score"] for s in students]
print("Count:", len(scores))
print("Mean:", sum(scores) / len(scores))
print("Min:", min(scores), "Max:", max(scores))

branch_count = {}
for s in students:
    b = s["Branch"]
    branch_count[b] = branch_count.get(b, 0) + 1
print("Students per branch:", branch_count)

# Step 4: filter (score 60 ya usse zyada)
passed = []
for s in students:
    if s["Score"] >= 60:
        passed.append(s)
print("Students with score >= 60:", len(passed))

# Step 5a: JSON
with open("output.json", "w") as f:
    json.dump(passed, f, indent=4)

# Step 5b: XML
root = ET.Element("students")
for s in passed:
    st = ET.SubElement(root, "student")
    ET.SubElement(st, "id").text = s["ID"]
    ET.SubElement(st, "name").text = s["Name"]
    ET.SubElement(st, "branch").text = s["Branch"]
    ET.SubElement(st, "score").text = str(s["Score"])
    ET.SubElement(st, "status").text = s["Status"]
ET.ElementTree(root).write("output.xml")

# Step 5c: HTML table (CSS ke saath)
html = "<html><head><style>"
html += "table{border-collapse:collapse} th,td{border:1px solid black;padding:6px} th{background:lightblue}"
html += "</style></head><body><h2>Student Report</h2><table>"
html += "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
for s in passed:
    html += "<tr><td>" + s["ID"] + "</td><td>" + s["Name"] + "</td><td>" + s["Branch"]
    html += "</td><td>" + str(s["Score"]) + "</td><td>" + s["Status"] + "</td></tr>"
html += "</table></body></html>"
with open("output.html", "w") as f:
    f.write(html)

print("Files created: output.json, output.xml, output.html")
