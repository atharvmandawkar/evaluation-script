import requests, sys

try:
    r = requests.get("http://localhost:5000/", timeout=5)
    print("Evaluation Score: 90" if r.status_code == 200 else "Evaluation Score: 20")
except:
    print("Evaluation Score: 0")
