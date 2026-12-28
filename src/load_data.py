import csv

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
            if row['Total reviews'] > 0:
                row['Rating'] = (row['Positive'] / row['Total reviews']) * 100
            else:
                row['Rating'] = None
            games.append(row)
    return games

games = load_data('../data/source.csv')

for game in games[:5]:
    if game['Rating'] is not None:
        print(f"{game['Name']} — {game['Rating']:.2f}%")
    else:
        print(f"{game['Name']} — Нет отзывов")
