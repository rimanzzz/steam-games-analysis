import csv

def price_category(price):
    if price == 0:
        return 'Бесплатная'
    elif price <= 5:
        return 'Недорогая'
    elif price <= 15:
        return 'Бюджетная'
    elif price <= 30:
        return 'Средняя'
    elif price <= 60:
        return 'Дорогая'
    else:
        return 'Премиальная'

def load_data(filename):
    games = []
    with open(filename, 'r', encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['Year'] = int(row['Release date'][-4:])
            row['AppID'] = int(row['AppID'])
            row['Price'] = float(row['Price'])
            row['Positive'] = int(row['Positive'])
            row['Negative'] = int(row['Negative'])
            row['Total reviews'] = row['Positive'] + row['Negative']
            row['Price category'] = price_category(row['Price'])
            if row['Total reviews'] > 0:
                row['Rating'] = (row['Positive'] / row['Total reviews']) * 100
            else:
                row['Rating'] = None
            if len(row['Genres']) > 0:
                genres = row['Genres'].split(',')
                row['Is indie'] = 'Indie' in genres
            else:
                row['Is indie'] = None
            games.append(row)
    return games

games = load_data('../data/source.csv')

for game in games[:10]:
    print(game['Name'], game['Genres'], game['Is indie'])