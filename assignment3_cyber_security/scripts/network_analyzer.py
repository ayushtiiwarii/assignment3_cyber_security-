import csv,collections,statistics
from datetime import datetime as D
f="%Y-%m-%d %H:%M:%S"
g=collections.defaultdict(list);out=collections.Counter()
for r in csv.DictReader(open("evidence/network_flows.csv")):
    g[(r["src"],r["dst"],r["port"])].append(D.strptime(r["timestamp"],f))
    if not r["dst"].startswith("10."): out[r["dst"]]+=int(r["bytes"])
for k,ts in g.items():
    if len(ts)>=10:
        iv=[(b-a).total_seconds() for a,b in zip(ts,ts[1:])]
        print(k,len(ts),"connections, mean interval",round(statistics.mean(iv)),"s, stdev",round(statistics.pstdev(iv),1),"-> BEACONING" if statistics.pstdev(iv)<5 else "")
for d,b in out.items():
    if b>10**9: print(f"Large upload to {d}: {b/1e9:.1f} GB -> POSSIBLE EXFILTRATION")
