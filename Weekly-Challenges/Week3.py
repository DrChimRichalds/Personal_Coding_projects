from io import StringIO
import pandas as pd

coverage = pd.read_csv(StringIO("""county_id,coverage_raw
C01,24%
C02,0%
C03,NR †
C04,38%
C05,46%
"""))

counties = pd.read_csv(StringIO("""county_id,county_type
C01,rural
C02,rural
C03,urban
C05,urban
C06,rural
"""))

#print(coverage.info())

#Clean coverage_raw into a numeric coverage_pct column. Preserve the zero and keep the original text.


coverage['coverage_cleaned'] = coverage['coverage_raw']
coverage['coverage_cleaned']= coverage['coverage_cleaned'].str.replace('%',"", regex = False)
coverage['coverage_cleaned'] = coverage['coverage_cleaned'].str.replace('NR †', "", regex = False)
coverage['coverage_cleaned'] = pd.to_numeric(coverage['coverage_cleaned'], errors = 'coerce')


#Join the county classifications onto coverage. Keep every coverage row and identify IDs with no match in counties.
coverage_counties = pd.merge(coverage, counties, on = 'county_id', how = 'left')

#print(coverage_counties)

#For rural and urban counties, report total rows, reported estimates, and mean reported coverage. Use only rows with a known county type in this summary.

rural_counties = coverage_counties[coverage_counties['county_type']=='rural']
print(f'number of rural coutnies {rural_counties.count}')
print(f'The mean for rural counties {rural_counties['coverage_cleaned'].mean()}')

print(f'The mean for urban counties {coverage_counties[coverage_counties['county_type']=='urban']['coverage_cleaned'].mean()}')

print(f'The count for urban counties {coverage_counties[coverage_counties['county_type']=='urban']['coverage_cleaned'].count()}')

