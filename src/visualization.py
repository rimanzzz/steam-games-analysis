import matplotlib.pyplot as plt
from pathlib import Path
from load_data import load_data
from analysis import rating_by_year, rating_by_category

games = load_data('../data/source.csv')

charts = Path('../charts')
charts.mkdir(exist_ok=True)

year_ratings = rating_by_year(games)

years = sorted(year_ratings)
ratings = []

for year in years:
    ratings.append(year_ratings[year])

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(years, ratings, marker='o', color='blue')

ax.set_title('Средний рейтинг игр Steam по годам выпуска')
ax.set_xlabel('Год выпуска')
ax.set_ylabel('Средний рейтинг, %')
ax.grid(True, alpha=0.3)

fig.savefig(charts / '01_rating_by_year.png',
            dpi=160, bbox_inches='tight')

plt.show()
