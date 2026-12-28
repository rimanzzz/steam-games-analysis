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
print(f'Лучшая категория: {category} — {rating:.2f}%')