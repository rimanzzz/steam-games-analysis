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

# Столбчатая диаграмма
category_ratings = rating_by_category(games)

categories = ['Бесплатная', 'Недорогая', 'Бюджетная',
              'Средняя', 'Дорогая', 'Премиальная']

ratings = []

for category in categories:
    ratings.append(category_ratings[category])

fig, ax = plt.subplots(figsize=(12, 6))

bars = ax.bar(categories, ratings, color='steelblue')
ax.bar_label(bars, fmt='%.2f', padding=3)

ax.set_title('Средний рейтинг игр Steam по ценовым категориям')
ax.set_xlabel('Ценовая категория')
ax.set_ylabel('Средний рейтинг, %')
ax.set_ylim(0, 100)
ax.grid(axis='y', alpha=0.3)

fig.savefig(charts / '02_rating_by_category.png',
            dpi=160, bbox_inches='tight')

plt.show()

prices = []

for game in games:
    if 0 <= game['Price'] <= 60:
        prices.append(game['Price'])

fig, ax = plt.subplots(figsize=(12, 6))

ax.hist(prices, bins=30, range=(0, 60),
        color='steelblue', edgecolor='black')

ax.set_title('Распределение стоимости игр Steam до 60 долларов')
ax.set_xlabel('Стоимость игры, $')
ax.set_ylabel('Количество игр')
ax.grid(axis='y', alpha=0.3)

fig.savefig(charts / '03_price_distribution.png',
            dpi=160, bbox_inches='tight')

plt.show()

prices = []
ratings = []

for game in games:
    if (0 <= game['Price'] <= 60
            and game['Total reviews'] >= 100
            and game['Rating'] is not None):
        prices.append(game['Price'])
        ratings.append(game['Rating'])

fig, ax = plt.subplots(figsize=(12, 6))

ax.scatter(prices, ratings, s=12, alpha=0.25, color='steelblue')

ax.set_xlim(0, 60)
ax.set_ylim(0, 100)

ax.set_title('Связь стоимости и рейтинга игр Steam\n'
             '(до 60 долларов, не менее 100 отзывов)')
ax.set_xlabel('Стоимость игры, $')
ax.set_ylabel('Пользовательский рейтинг, %')
ax.grid(alpha=0.3)

fig.savefig(charts / '04_price_rating.png',
            dpi=160, bbox_inches='tight')

plt.show()