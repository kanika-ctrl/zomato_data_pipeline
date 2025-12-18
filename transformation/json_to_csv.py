import json
import pandas as pd
import os
def clean_restaurants(raw_data):
  elements=raw_data["elements"]
  cleaned_list=[]
  for e in elements:
    if e.get("tags","").get("amenity")=="restaurant":
        new_dict={
            "id":e.get("id"),
            "lat":e.get("lat"),
            "lon":e.get("lon"),
            "name":e.get("tags","").get("name"),
            "cuisine":e.get("tags","").get("cuisine")
        }
        cleaned_list.append(new_dict)

  df=pd.DataFrame(cleaned_list)
  df = df.dropna(subset=['lat', 'lon', 'name'])
  df['name']=(df['name']
              .astype(str)
              .str.lower()
              .str.strip()
              .str.replace(r"\s+"," ",regex=True)
              )

  df['lat']=df['lat'].astype(float).round(5)
  df['lon']=df['lon'].astype(float).round(5)
  df = df.drop_duplicates(subset=['lat', 'lon', 'name'])

  df['cuisine']=df['cuisine'].fillna('Unknown')

  return df
