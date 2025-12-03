import pandas as pd

def clean_historical_jobs(file_path="data/offerzen_jobs_history_raw.csv"):
    df = pd.read_csv(file_path)
    
    # Basic cleaning
    df['title'] = df['title'].str.strip()
    df['department'] = df['department'].str.strip()
    df['location'] = df['location'].str.strip()
    
    # Convert dates
    df['open_date'] = pd.to_datetime(df['open_date'], errors='coerce')
    df['close_date'] = pd.to_datetime(df['close_date'], errors='coerce')
    
    # Drop duplicates
    df = df.drop_duplicates(subset=['job_id'])
    
    # Fill missing company_name if any
    df['company_name'] = df['company_name'].fillna('OfferZen')
    
    return df

if __name__ == "__main__":
    df_clean = clean_historical_jobs()
    df_clean.to_csv("data/offerzen_jobs_history_clean.csv", index=False)
    print("Cleaned historical jobs saved to data/offerzen_jobs_history_clean.csv")
