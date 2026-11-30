# Assignment 3 - Case Omega
Ransomware attack on a healthcare network. Ayush Tiwari, 2301730150. All data is fictional (classroom simulation).

| File | What it is |
|---|---|
| evidence/email_header.txt | Phishing email with the macro attachment |
| evidence/proc_events.csv | Endpoint events from first macro run to the ransom note |
| evidence/network_flows.csv | Network flows with beaconing and the 38 GB upload |
| evidence/iocs.md | Indicators of compromise |
| scripts/network_analyzer.py | Detects beaconing and large uploads |
| scripts/timeline_builder.py | Sorts endpoint events into a timeline |
| scripts/hash_generator.py | SHA-256 of every evidence file |
| hashes/hash_values.txt | Output of hash_generator.py |

Run: `python scripts/network_analyzer.py`, `python scripts/timeline_builder.py`
