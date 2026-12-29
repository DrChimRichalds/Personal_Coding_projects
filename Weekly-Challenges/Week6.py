
from io import StringIO

import pandas as pd
from scipy.stats import binomtest

survey = pd.read_csv(StringIO("""county,vaccinated,surveyed
Aspen,10,25
Birch,40,100
"""))


""" 
Calcualte each county's observed coverage percentage

"""
survey['coverage'] = survey['vaccinated']/survey['surveyed']*100
print(survey['coverage'])



"""
2. Use SciPy to calculate a 95% Wilson confidence interval for each county’s coverage. Store the lower bound, upper bound, and interval width in your DataFrame.

"""

from scipy.stats import binomtest

intervals = []
p_values = []

for row in survey.itertuples(index=False):
    test = binomtest(k=row.vaccinated, n=row.surveyed, p=0.5)
    ci = test.proportion_ci(confidence_level=0.95, method="wilson")

    intervals.append((ci.low, ci.high))
    p_values.append(test.pvalue)

survey["95_CI_interval"] = intervals
survey["Pvalues"] = p_values

print(survey[["county", "95_CI_interval", "Pvalues"]])

"""
3. Compare the interval widths in percentage points. Explain why the widths differ even though the observed percentages agree.

Birch has a far larger sample size so there is a CI that more accurately reflects the population as opposed to what you observed is up to chance. Whereas, the CI in Aspen is lower and smaller partially because of the chance that what you are seeing is chance

"""
