from os import name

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

#print(df.groupby("Case_ID")["Evidence_Count"].count().sort_values(ascending=False).head())
#name = input("Enter name to search for: ")
#result = df[df["First_Name"] == name]
#print(result)
#case = input("Enter case to search for: ")
#search = df[df["Case_ID"] == case]
#print(search)

#severity = df.groupby("Case_ID")["Crime_Severity"].count().sort_values(ascending=False)
#print(severity)
#evidence_count = df.groupby('Case_ID')['Evidence_Count'].count().sort_values(ascending=False)
#print(evidence_count)

