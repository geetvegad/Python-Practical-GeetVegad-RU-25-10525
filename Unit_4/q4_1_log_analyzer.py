# Name: Geet Vegad | Roll No: RU-25-10525 | Unit: 4 | Question: 4.1
# Log file analyzer
from datetime import datetime

# Step 1: server.log banao (write mode "w")
log_lines = [
    "2026-12-01 09:00:01 INFO Server started",
    "2026-12-01 09:05:10 INFO User login successful",
    "2026-12-01 09:10:22 WARNING Disk usage high",
    "2026-12-01 09:15:45 ERROR Database connection failed",
    "2026-12-01 09:20:03 INFO Request processed successfully",
    "2026-12-01 09:25:30 INFO User login successful",
    "2026-12-01 09:30:12 WARNING Slow response detected",
    "2026-12-01 09:35:50 ERROR Request timeout error",
    "2026-12-01 09:40:09 INFO Request processed successfully",
    "2026-12-01 09:45:33 INFO Backup completed",
    "2026-12-01 09:50:14 WARNING Disk usage high",
    "2026-12-01 09:55:41 INFO User logout successful",
    "2026-12-01 10:00:02 ERROR Database connection failed",
    "2026-12-01 10:05:27 INFO Request processed successfully",
    "2026-12-01 10:10:48 INFO Cache refreshed",
    "2026-12-01 10:15:19 WARNING Retry attempt failed",
    "2026-12-01 10:20:36 INFO User login successful",
    "2026-12-01 10:25:55 INFO Backup completed",
    "2026-12-01 10:30:08 ERROR File not found",
    "2026-12-01 10:35:44 INFO Request processed successfully",
]
with open("server.log", "w") as f:
    for line in log_lines:
        f.write(line + "\n")

# Step 2: file padho (read mode "r") aur count karo
total_lines = 0
total_words = 0
total_chars = 0
info = warning = error = 0
word_count = {}                      # dictionary: word -> kitni baar aaya

with open("server.log", "r") as f:
    for line in f:
        total_lines += 1
        total_chars += len(line)
        parts = line.split()
        total_words += len(parts)
        if "INFO" in parts:
            info += 1
        elif "WARNING" in parts:
            warning += 1
        elif "ERROR" in parts:
            error += 1
        for w in parts[3:]:          # pehle 3 hisse date, time, level hain
            w = w.lower()
            word_count[w] = word_count.get(w, 0) + 1

# Step 3: top 5 words (5 baar sabse bada dhundo)
top5 = []
for i in range(5):
    best = ""
    for w in word_count:
        if best == "" or word_count[w] > word_count[best]:
            best = w
    top5.append((best, word_count[best]))
    del word_count[best]

# Step 4: report.txt likho
with open("report.txt", "w") as r:
    r.write("LOG REPORT\n")
    r.write("Total lines: " + str(total_lines) + "\n")
    r.write("Total words: " + str(total_words) + "\n")
    r.write("Total characters: " + str(total_chars) + "\n")
    r.write("INFO: " + str(info) + "\nWARNING: " + str(warning) + "\nERROR: " + str(error) + "\n")
    r.write("Top 5 words:\n")
    for w, c in top5:
        r.write("  " + w + " : " + str(c) + "\n")

# Step 5: audit.txt mein add karo (append mode "a")
with open("audit.txt", "a") as a:
    a.write("Report generated at " + str(datetime.now()) + "\n")

with open("report.txt") as r:
    print(r.read())
