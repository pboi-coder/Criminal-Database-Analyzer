import numpy
import pandas as pd

df = pd.read_csv('../criminal_records.csv')

#print(df[df.duplicated(subset="Case_ID", keep='first')])
#print(df.isna())
#print(df.groupby("Crime_Type")["Case_ID"].count())
#print(df.groupby("Case_Status")["Case_ID"].count())

case_types = df.groupby("Case_Status")["Case_ID"].count()
#print(case_types.sort("Case_ID"))
