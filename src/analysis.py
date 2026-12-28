from load_data import load_data

games = load_data('../data/source.csv')

def average_price(games):
    if not games:
        return None

    total = 0
    for game in games:
        total += game['Price']
    return total / len(games)

def average_rating(games):
    total = count = 0

    for game in games:
        if game['Rating'] is not None:
            total += game['Rating']
            count += 1

    if count > 0:
        return total / count
    return None

print(f'Количество игр: {len(games)}')
print(f'Средняя цена: {average_price(games):.2f} $')
print(f'Средний рейтинг: {average_rating(games):.2f}%')