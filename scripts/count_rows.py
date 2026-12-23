import csv, sqlite3, sys
con = sqlite3.connect(sys.argv[1])
rows = con.execute(
    "SELECT mailbox, SUM(row_count) FROM parquet_shards GROUP BY mailbox"
).fetchall()
rows.sort(key=lambda r: (r[0], r[1]))
w = csv.writer(sys.stdout)
w.writerow(["mailbox", "rows"])
w.writerows(rows)