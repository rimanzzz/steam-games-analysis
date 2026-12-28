import numpy as np
from load_data import load_data

games = load_data('../data/source.csv')

prices = []
reviews = []

for game in games:
    prices.append(game['Price'])
    reviews.append([game['Positive'], game['Negative']])

arr = np.array(prices)

mean_price = np.mean(arr)

print(f'Форма массива: {arr.shape}')
print(f'Средняя цена: {mean_price:.2f} $')
print(f'Максимальная цена: {np.max(arr):.2f} $')

mask = arr > mean_price
above_average = arr[mask]

print(f'Количество игр дороже среднего: {len(above_average)}')

percentage = len(above_average) / len(arr) * 100
print(f'Доля игр дороже среднего: {percentage:.2f}%')

table = np.array(reviews)

print(f'Форма двумерного массива: {table.shape}')
print('Первые три строки и два столбца:')
print(table[:3, :2])