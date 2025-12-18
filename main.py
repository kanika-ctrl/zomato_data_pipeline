import os, json
from transformation.json_to_csv import clean_restaurants
from ingestion.fetch_restaurants import fetch_restaurant
from datetime import datetime
import pandas as pd
def main():
 run_date = datetime.now().strftime("%Y%m%d")
 base_path = os.path.dirname(os.path.abspath(__file__))
 raw_dir = os.path.join(base_path, "data", "raw")
 processed_dir = os.path.join(base_path, "data", "processed")

#----------------------------FETCH---------------------------------------------------------------
 raw_data = fetch_restaurant()
 #--------------------save raw(dated)
 raw_path = os.path.join(raw_dir, f"restaurants_raw_{run_date}.json")
 with open(raw_path, "w", encoding="utf-8") as f:
        json.dump(raw_data, f, indent=2)

#----------------------------CLEAN----------------------------------------------------------------------
 df = clean_restaurants(raw_data)
 #--------------------save cleaned(data)
 processed_path = os.path.join(processed_dir, f"restaurants_cleaned_{run_date}.csv")
 df.to_csv(processed_path, index=False)

#----------------------SET BASED IMPLEMENTATION----------------------------------------------------
 cleaned_latest_path = os.path.join(processed_dir, "cleaned_data.csv")
 if not os.path.exists(cleaned_latest_path):
  final_df=df.copy()
 else:
  prev_df = pd.read_csv(cleaned_latest_path)
  prev_df["key"]=list(zip(prev_df["name"],prev_df["lat"],prev_df["lon"]))
  prev_keys=set(prev_df["key"])
  df["key"]=list(zip(df["name"],df["lat"],df["lon"]))
  todays_keys=set(df["key"])
  new_keys=todays_keys-prev_keys
  common_keys=todays_keys & prev_keys
  final_df=df[df["key"].isin(new_keys|common_keys)].copy()
  final_df.drop(columns=["key"],inplace=True)
  prev_df.drop(columns=["key"],inplace=True)
#----------------------------OVERWRITE------------------------------------------------
 final_df.to_csv(cleaned_latest_path,index=False)

if __name__ == "__main__":
    main()
