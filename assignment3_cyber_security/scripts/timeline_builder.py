import csv
rows=sorted(csv.DictReader(open("evidence/proc_events.csv")),key=lambda r:r["timestamp"])
for r in rows: print(r["timestamp"],r["host"],r["event"],r["detail"])
