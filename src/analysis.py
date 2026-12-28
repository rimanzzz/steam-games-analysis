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

def compare_reviews(games):
    free_total = 0
    paid_total = 0
    free_count = 0
    paid_count = 0
    for game in games:
        if game['Price'] == 0:
            free_count += 1
            free_total += game['Total reviews']
        else:
            paid_count += 1
            paid_total += game['Total reviews']
    if free_count > 0:
        average_free = free_total / free_count
    else:
        average_free = None

    if paid_count > 0:
        average_paid = paid_total / paid_count
    else:
        average_paid = None

    return average_free, average_paid

free, paid = compare_reviews(games)

def save_results(games):
    ratings = rating_by_category(games)
    year_ratings = rating_by_year(games)
    category, rating = best_category(ratings)
    indie_rating, non_indie_rating = compare_indie(games)
    free, paid = compare_reviews(games)

    with open('../results/answers.txt', 'w', encoding='utf-8') as file:
        file.write('АНАЛИЗ ВИДЕОИГР STEAM\n\n')

        file.write(f'Количество игр: {len(games)}\n')
        file.write(f'Средняя цена: {average_price(games):.2f} $\n')
        file.write(f'Средний рейтинг: {average_rating(games):.2f}%\n')
        file.write(f'Лучшая ценовая категория: {category} — {rating:.2f}%\n')

        file.write('\nСравнение инди-игр и остальных игр:\n')
        file.write(f'Инди-игры: {indie_rating:.2f}%\n')
        file.write(f'Остальные игры: {non_indie_rating:.2f}%\n')

        file.write('\nСреднее количество отзывов:\n')
        file.write(f'Бесплатные игры: {free:.2f}\n')
        file.write(f'Платные игры: {paid:.2f}\n')

        file.write('\nСредний рейтинг по ценовым категориям:\n')
        for category, rating in ratings.items():
            file.write(f'{category}: {rating:.2f}%\n')

        file.write('\nСредний рейтинг по годам выпуска:\n')
        for year in sorted(year_ratings):
            file.write(f'{year}: {year_ratings[year]:.2f}%\n')


if __name__ == '__main__':
    games = load_data('../data/source.csv')
    save_results(games)

    with open('../results/answers.txt', 'r', encoding='utf-8') as file:
        print(file.read())
