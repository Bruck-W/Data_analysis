import pandas as pd 
import numpy as np
url = 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv'
df = pd.read_csv(url, header = None)
print("Here are the first five rows:")
# print(df.head(5))
print("\nHere are the last 10 rows:")
# print(df.tail(10))
headers = ["symboling","normalized-losses","make","fuel-type","aspiration", "num-of-doors","body-style",
         "drive-wheels","engine-location","wheel-base", "length","width","height","curb-weight","engine-type",
         "num-of-cylinders", "engine-size","fuel-system","bore","stroke","compression-ratio","horsepower",
         "peak-rpm","city-mpg","highway-mpg","price"]
df.columns = headers
print("\nHere's the updated data set with column headers:")
# print(df.head(5))
df1 = df.replace('?',np.nan)
df = df1.dropna(subset=['price'],axis = 0)
'''
axis=0 → means drop rows (not columns).
axis=0 = rows
axis=1 = columns
'''
# print(df.head(20))

# Use print(df.columns) to print out the names of the columns
df.to_csv('automobile.csv',index= False)
'''
index=False → tells pandas not to write the DataFrame’s index (row numbers/labels) into the CSV file.
'''

