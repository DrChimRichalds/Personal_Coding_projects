# from io import StringIO
# import pandas as pd

# csv_data = """county,coverage_raw
# Aspen,42.5%
# Birch,0%
# Cedar,NR †
# Douglas,—
# Elm,0.8%
# Fir, 51.2% †
# Grove,
# Hazel,38.5%
# """

# df = pd.read_csv(StringIO(csv_data), keep_default_na=False)

# #TODO: Inspect coverage_raw, then create a numeric column called coverage_pct. Keep the original column so you can compare values before and after cleaning.


# df.info()
# # print(df['coverage_raw'].isnull())
# # print(df['coverage_raw'].unique())
# # print(df['coverage_raw'].value_counts())

# df['coverage_pct']= df['coverage_raw']
# df.info()

# #TODO: ##Count the missing estimates, exact zeros, and values strictly between 0% and 1%.

# print("Number of exact zero estimates:", (df['coverage_pct'] == '0%').sum())
# df['coverage_pct'] = df['coverage_pct'].replace(['NR †', '—', ''], pd.NA)
# df['coverage_pct']=df['coverage_pct'].str.replace(" †", "", regex=False)
# df['coverage_pct'] = df['coverage_pct'].str.rstrip('%')
# df['coverage_pct'] = pd.to_numeric(
#     df['coverage_pct'], errors="coerce"
# )
# print("Number of missing estimates:", df['coverage_pct'].isnull().sum())
# print("Cleaned coverage estimates:")
# print(df['coverage_pct'])

# print("Number of values strictl between 0 and 1::", df['coverage_pct'].apply(lambda x: 0 < x < 1).sum())
# #TODO: ##Calculate the mean of the reported county estimates. In one sentence, explain what that mean represents.chat

# print("Mean of coverage estimates:", df['coverage_pct'].mean())


from io import StringIO
import pandas as pd

csv_data = """county,month,vaccine,age_group,coverage_raw
Aspen,8,seasonal,18-64,2%
Birch,8,seasonal,18-64,0%
Cedar,8,seasonal,18-64,NR †
Aspen,10,seasonal,18-64,24%
Birch,10,seasonal,18-64,16%
Cedar,10,seasonal,18-64,38%
Douglas,10,seasonal,18-64,—
Aspen,8,seasonal_or_h1n1,18-64,5%
Birch,10,seasonal_or_h1n1,18-64,21%
Aspen,10,seasonal,65+,45%
"""

df = pd.read_csv(StringIO(csv_data))
# print(df.info())
# print(df.nunique())
# print(df['coverage_raw'].unique)
# print("the number of null original values are" , df['coverage_raw'].isnull().sum())


#Filter to seasonal coverage for adults aged 18-64. Clean coverage_raw into a numeric percentage, preserving the reported zero.

df_age_selected = df[df['age_group']=='18-64']
# df_age_selected.info()
df_age_selected['coverage_cleaned'] = df_age_selected['coverage_raw']
df_age_selected['coverage_cleaned']= df_age_selected['coverage_cleaned'].str.replace('%',"", regex = False)
df_age_selected['coverage_cleaned'] = df_age_selected['coverage_cleaned'].str.replace('NR †', "", regex = False)
df_age_selected['coverage_cleaned'] = pd.to_numeric(df_age_selected['coverage_cleaned'], errors = 'coerce')

# df_age_selected.info()
# print("the number of null cleaned values are" , df_age_selected['coverage_cleaned'].isnull().sum())


#Group by month and calculate the total rows, the number of reported estimates, and the mean of those estimates.
print(df_age_selected['month'].unique())
df_age_selected_month_1 = df_age_selected[df_age_selected['month']==8]
df_age_selected_month_2 = df_age_selected[df_age_selected['month']==10]
# df_age_selected_month_1.info()
# df_age_selected_month_2.info()
print("Average percentage for cleaned estimates for 18-64 in the month of august", df_age_selected_month_1['coverage_cleaned'].mean())
print("Average percentage for cleaned estimated for 18-64 in the month of October", df_age_selected_month_2['coverage_cleaned'].mean())

#Find the counties with reported estimates in both months. Recalculate the monthly means using those counties and compare the two August-to-October changes in percentage points.

df_3 = df
df_3['coverage_cleaned'] = df_3['coverage_raw']
df_3['coverage_cleaned']= df_3['coverage_cleaned'].str.replace('%',"", regex = False)
df_3['coverage_cleaned'] = df_3['coverage_cleaned'].str.replace('NR †', "", regex = False)
df_3['coverage_cleaned'] = pd.to_numeric(df_3['coverage_cleaned'], errors = 'coerce')

reported = df_3.dropna(subset = ['coverage_cleaned'])
months_per_county = reported.groupby('county')['month'].nunique()

matched_counties = months_per_county[months_per_county.eq(2)].index
print(type(matched_counties))

matched = reported.loc[reported['county'].isin(matched_counties)]
print(matched)
matched_means = matched.groupby('month')['coverage_cleaned'].mean()
print(matched_means)



### computer solution

mask = df["vaccine"].eq("seasonal") & df["age_group"].eq("18-64")
seasonal = df.loc[mask].copy()

cleaned = (
    seasonal["coverage_raw"]
    .str.replace("%", "", regex=False)
    .str.replace("†", "", regex=False)
    .str.strip()
)
seasonal["coverage_pct"] = pd.to_numeric(cleaned, errors="coerce")

monthly = seasonal.groupby("month")["coverage_pct"].agg(
    total_rows="size",
    reported="count",
    mean_pct="mean",
)

reported = seasonal.dropna(subset=["coverage_pct"])
months_per_county = reported.groupby("county")["month"].nunique()
matched_counties = months_per_county[months_per_county.eq(2)].index

matched = reported.loc[reported["county"].isin(matched_counties)]
matched_means = matched.groupby("month")["coverage_pct"].mean()

print(monthly)
print("Matched counties:", matched_counties.tolist())
print("Matched means:", matched_means.to_dict())
print("All reported change:", monthly.loc[10, "mean_pct"] - monthly.loc[8, "mean_pct"])
print("Matched change:", matched_means.loc[10] - matched_means.loc[8])