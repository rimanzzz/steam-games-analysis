import csv

columns = ['AppID', 'Name', 'Release date', 'Price',
           'Positive', 'Negative', 'Genres']

count = 0
with open('../data/games.csv', 'r', encoding='utf-8', newline='') as file:
    with open('../data/source.csv', 'w', encoding='utf-8', newline='') as new_file:
        writer = csv.DictWriter(new_file, fieldnames=columns)
        writer.writeheader()
        reader = csv.DictReader(file)
        for row in reader:
            new_row = {}
            for key in columns:
                new_row[key] = row[key]

            writer.writerow(new_row)
            count += 1

print(count)

