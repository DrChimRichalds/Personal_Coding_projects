

import pandas as pd

path = "/Users/charlesmullins/Documents/Documents - Charles’s MacBook Air/2026/Udemy_COurses/Python_Data_science/Refactored_Py_DS_ML_Bootcamp-master/04-Pandas-Exercises"

sal = pd.read_csv(f"{path}/Salaries.csv")

# print(sal.head())

sal.info()

# print(sal['BasePay'].mean())

# print(sal['OvertimePay'].max())

# ** What is the job title of JOSEPH DRISCOLL ? Note: Use all caps, otherwise you may get an answer that doesn't match up (there is also a lowercase Joseph Driscoll). **

# print(sal[sal['EmployeeName']=='JOSEPH DRISCOLL']['JobTitle'])

# print(sal[sal['EmployeeName']== 'JOSEPH DRISCOLL']['TotalPayBenefits'])

# print(sal[sal['TotalPayBenefits']== sal['TotalPayBenefits'].min()]['EmployeeName'])

# print(sal.groupby('Year')['TotalPay'].mean())

# print(sal['JobTitle'].nunique())

# print(sal['JobTitle'].value_counts().head())

#.count()

# print(sum(sal[sal['Year']==2013]['JobTitle'].value_counts()==1))

print(sum(sal[sal['JobTitle'].str.contains('Chief',case=False, na=False)]['JobTitle'].value_counts()))

sal['title length'] = sal['JobTitle'].apply(len)
# sal['Salary length'] = sal['TotalPay'].apply(len)

print(sal[['title length','TotalPayBenefits']].corr())