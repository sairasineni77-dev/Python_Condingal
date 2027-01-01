import numpy as np

# Gold medal counts: rows = countries (5), columns = Olympic years (4)
countries = ["USA", "China", "Russia", "UK", "Australia"]
olympics = [2008, 2012, 2016, 2020]
medals = np.array([
    [36, 46, 46, 39],  # USA
    [51, 38, 26, 38],  # China
    [23, 24, 19, 20],  # Russia
    [19, 29, 27, 22],  # UK
    [14, 8, 8, 17],    # Australia
])

# Rank each country per Olympics by counting how many scored strictly higher
for i, country in enumerate(countries):
    ranks = [np.sum(medals[:, j] > medals[i, j]) + 1 for j in range(len(olympics))]

# Weighted average favors recent Games; weights must sum to 1.0
weights = np.array([0.1, 0.2, 0.3, 0.4])
predictions = np.average(medals, axis=1, weights=weights)