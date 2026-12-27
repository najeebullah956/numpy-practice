# NumPy Practice

NumPy practice projects by a BS Cybersecurity student at the University of Peshawar.

## Projects

### 1. Failed Login Detector (`failed_login_detector.py`)

A small script that counts failed login attempts per IP address and flags suspicious IPs.

- Uses **simulated data**, not real logs: 200 random failed logins across 10 IPs, plus 150 extra attempts from one "attacker" IP.
- Counts attempts per IP with `np.unique(..., return_counts=True)`.
- Flags any IP above a threshold (40 failures) with `np.where`.

**Sample result:** IP 4 is flagged with 170 failed attempts.

**How to run:**

```
pip install numpy
python failed_login_detector.py
```

## Skills practiced

NumPy arrays, random numbers, `unique`, `where`, `concatenate`, and boolean comparisons.

## Next steps

- Read real log files with Pandas
- Build a machine learning model to detect suspicious activity
