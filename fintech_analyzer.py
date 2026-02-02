import csv

revenue = 0
total = 0
success = 0
failed = 0

with open("transactions.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        total += 1
        amount = int(row["amount"])
        status = row["status"]

        if status == "Success":
            revenue += amount
            success += 1
        else:
            failed += 1

success_rate = (success / total) * 100
failure_rate = (failed / total) * 100

print("Total Revenue:", revenue)
print("Success Rate:", round(success_rate, 2), "%")
print("Failure Rate:", round(failure_rate, 2), "%")

if failure_rate > 30:
    print("Insight: High payment failure rate. Investigate gateway or UX issues.")
else:
    print("Insight: Payment performance looks healthy.")
