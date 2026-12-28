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

def rating_by_category(games):
    totals = {}
    counts = {}
    for game in games:
        if game['Rating'] != None:
            category = game['Price category']
            totals[category] = totals.get(category, 0) + game['Rating']
            counts[category] = counts.get(category, 0) + 1
    averages = {}
    for key in totals:
        averages[key] = totals[key] / counts[key]

    return averages


ratings = rating_by_category(games)


def best_category(ratings):
    best = None
    max_rating = -1
    for category, rating in ratings.items():
        if rating > max_rating:
            max_rating = rating
            best = category
    return best, max_rating
category, rating = best_category(ratings)

def rating_by_year(games):
    totals = {}
    counts = {}
    for game in games:
        if game['Rating'] is not None:
            year = game['Year']
            totals[year] = totals.get(year, 0) + game['Rating']
            counts[year] = counts.get(year, 0) + 1
    ratings_year = {}
    for key in totals:
        ratings_year[key] = totals[key] / counts[key]
    return ratings_year
year_ratings = rating_by_year(games)

def compare_indie(games):
    indie = []
    non_indie = []

    for game in games:
        if game['Is indie'] is True:
            indie.append(game)
        elif game['Is indie'] is False:
            non_indie.append(game)

    return average_rating(indie), average_rating(non_indie)


indie_rating, non_indie_rating = compare_indie(games)

print(f'Инди-игры: {indie_rating:.2f}%')
print(f'Остальные игры: {non_indie_rating:.2f}%')