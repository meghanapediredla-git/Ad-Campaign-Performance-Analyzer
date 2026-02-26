import pandas as pd
#read csv file
df=pd.read_csv("campaign_data.csv")

#display data
print("Original Data:")
print(df)

#calculate CTR
df["CTR"]=df["clicks"]/df["impressions"]

#calculate Conversion Rate
df["Conversion_Rate"]= df["conversions"]/df["clicks"]

#flag underperforming campaigns
df["Underperforming"]=df["CTR"] < 0.02

#detect duplicates
duplicates=df[df.duplicated("campaign_id",keep=False)]
print("\nDuplicate Campaigns:")
print(duplicates)

#sort by CTR
df_sorted = df.sort_values(by="CTR", ascending=False)

#export report
df_sorted.to_csv("campaign_report.csv",index=False)

print("\nReport Generated Successfully.")

import matplotlib.pyplot as plt
#plot CTR for each campaign
plt.figure()
plt.bar(df["campaign_id"].astype(str),df["CTR"])
plt.xlabel("Campaign ID")
plt.ylabel("CTR")
plt.title("Campaign CTR Comparision")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("ctr_visualization.png")
plt.close()
print("CTR visualization saved as ctr_visualization.png")

# TODO: Include campaign cost-per-click analysis in next version





