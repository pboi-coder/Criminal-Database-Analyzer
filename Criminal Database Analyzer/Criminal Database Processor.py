import numpy
import pandas as pd

df = pd.read_csv('criminal_records.csv')

#print(df[df.duplicated(subset="Case_ID", keep='first')])
#print(df.isna())
#print(df.groupby("Crime_Type")["Case_ID"].count())
#print(df.groupby("Case_Status")["Case_ID"].count())
#print((df[df["Case_Status"] == "Open"]).sort_values(["Case_ID"], ascending=False).head(10))
#print(df.groupby("Officer_Assigned")["Case_ID"].count())
#print(df.groupby("Age")["Suspect_ID"].count().mean())
#print(df.groupby("Suspect_ID")["Evidence_Count"].count().sort_values(ascending=False).head(5))

#
