import requests
import pandas as pd

GREENHOUSE_API = "https://api.greenhouse.io/v1/boards/offerzen/jobs?content=true"

def fetch_current_jobs():
    response = requests.get(GREENHOUSE_API)
    if response.status_code != 200:
        raise Exception(f"API request failed with status {response.status_code}")
    
    jobs = response.json().get("jobs", [])
    df = pd.json_normalize(jobs)
    
    return df

if __name__ == "__main__":
    df_jobs = fetch_current_jobs()
    df_jobs.to_csv("data/offerzen_jobs_current.csv", index=False)
    print("Current jobs saved to data/offerzen_jobs_current.csv")
