# Network flow triage
Can connection timing alone distinguish a suspicious callback from a scheduled health check? This small Python exercise demonstrates why an analyst needs more evidence.

## Reproduce the result
Download and extract the repository. Open a terminal in the folder containing triage.py. Use Python 3.11 or later. No packages or network connection are needed.

```powershell
python triage.py
python -m unittest -v
```

## Observed output
```text
192.0.2.1 -> 198.51.100.8 | 4 starts | gaps 59-61 s
192.0.2.3 -> 198.51.100.8 | 4 starts | gaps 30-30 s
```

The script groups records by source and destination, removes duplicate timestamps and sorts each group. It flags four or more distinct starts when the longest and shortest intervals differ by at most two seconds. This is a teaching threshold chosen for this fixture.

| Synthetic source | Scenario | Interpretation |
| --- | --- | --- |
| 192.0.2.1 | Unknown process | Gaps of 60, 59 and 61 seconds warrant review. Check the process owner and destination history. |
| 192.0.2.2 | Irregular browsing | Gaps vary substantially. The rule provides no verdict on safety. |
| 192.0.2.3 | Scheduled health check | A regular 30-second interval triggers a false positive. Confirm the schedule against monitoring records. |

## Limits and next steps
Timing cannot establish malware activity. Grouping by address can mix services. A missing event can also hide a regular pattern. Add destination port and protocol to the grouping key and compare results before adjusting the threshold.

To try another dataset, run `python triage.py example.csv` with time, src and dst columns. Use ISO timestamps with UTC offsets and valid IP addresses. The four tests cover ordering and the two-second boundary, duplicate starts, irregular gaps and malformed addresses.

## Provenance
AI-assisted portfolio demonstration inspired by network forensics coursework. All records are synthetic. No original assessment files or live incident data are included.
