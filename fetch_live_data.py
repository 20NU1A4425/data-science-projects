import requests
import csv
from datetime import datetime

print("=== Fetching LIVE Data - V2 ===")
print(f"Fetch Time: {datetime.now()}")

print("\n1. Fetching Live Currency...")
r = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout=20)
data = r.json()
print(f"LIVE: 1 USD = {data['rates']['INR']} INR on {data['date']}")

with open('../01-Excel/live_currency_raw.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['currency', 'to_inr', 'date'])
    w.writerow(['USD', data['rates']['INR'], data['date']])
    w.writerow(['EUR', data['rates']['INR']/data['rates']['EUR'], data['date']])
    w.writerow(['GBP', data['rates']['INR']/data['rates']['GBP'], data['date']])
    w.writerow(['CAD', data['rates']['INR']/data['rates']['CAD'], data['date']])
print("Saved live_currency_raw.csv")

print("\n2. Fetching Live AI Jobs...")
r2 = requests.get("https://remotive.com/api/remote-jobs?search=AI", timeout=20)
jobs = r2.json()['jobs']
print(f"LIVE: Found {len(jobs)} AI Jobs open right now")

with open('../01-Excel/live_jobs_raw.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['title', 'company', 'location', 'category', 'job_type', 'salary', 'url', 'posted_date'])
    for job in jobs[:100]:
        w.writerow([job['title'], job['company_name'], job['candidate_required_location'], job['category'], job['job_type'], job.get('salary', 'Not Disclosed'), job['url'], job['publication_date']])
print("Saved 100 live jobs")
print("\n=== DONE ===")
