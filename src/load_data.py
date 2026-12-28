import csv

def load_data(filename):
    games = []
    with open(filename, 'r', encoding='utf-8', newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            games.append(row)
    return games

games = load_data('../data/source.csv')

print(len(games))
print(games[0])
print(len(games[0]))