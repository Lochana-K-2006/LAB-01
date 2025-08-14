import requests
import pandas as pd

url = "https://remoteok.com/api"
headers = {"User-Agent": "Mozilla/5.0"}  
response = requests.get(url, headers=headers)


if response.status_code != 200:
    print("Failed to fetch data. Status code:", response.status_code)
    exit()

data = response.json()


jobs_list = []
for job in data[1:]:  
    jobs_list.append({
        "Company Name": job.get("company"),
        "Job Role": job.get("position"),
        "Location": job.get("location"),
        "Tags": ", ".join(job.get("tags", []))  
    })

df = pd.DataFrame(jobs_list)

df.to_csv("remoteok_jobs.csv", index=False)

print("✅ Data saved to remoteok_jobs.csv")
