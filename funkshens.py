import time
def output_reting(rating):

    sort_rating = sorted(rating.items(), key = lambda x: x[1]) 
    for i in sort_rating:
        print(f"Имя игрока: {i}, баллы: {sort_rating[i]}")

def itogi(sort_rating):
    print('баллы игроков', sort_rating)
    time.sleep(1)
    if len(sort_rating) > 2:
        print('Пользователь, хочешь ли ты отдать кому-нибудь балл?')
        unswer = input('введите ответ: ').lower()
        if unswer == 'да':
            name = input('введи имя этого игрока: ').strip().capitalize()
            try:
                sort_rating[name] += 1
            except KeyError:
                print('Игрок не найден')
    min_value = min(sort_rating.values())
    min_keys = [i for i, k in sort_rating.items() if k == min_value]
    if len(min_keys) > 1:
        while True:
            loser = input('у некоторых игроков одинаковое количество минимальных баллов, введи имя того, кого хочешь выкинуть из игры: ').strip().capitalize()
            if loser in sort_rating and loser in min_keys:
                del sort_rating[loser]
                break
    else:
        del sort_rating[min_keys[0]]
        loser = min_keys[0]
    print(sort_rating)
    time.sleep(2)
    print(f'наименьшее количество баллов набрал игрок {loser}, он выбывает из игры')