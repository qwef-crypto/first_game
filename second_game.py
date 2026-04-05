import random
import time
def second_game(sort_rating):
    dict_true = {
        "Встали человечки дружно в ряд, обо всём нам говорят": "буквы", 
        "В небе кружится, жужжит, мёд несёт, домой спешит": "пчела", 
        "Летом серый, зимой белый, в лесу прячется умело": "заяц", 
        "Долговязый Тимошка бежит по дорожке":"карандаш",
        "Снег на полях, лёд на водах, вьюга гуляет. Когда это бывает?": "зима"
         } 
    dict_false  = {
        "Встали человечки дружно в ряд, обо всём нам говорят": 
            [
                'снеговик', 
                'учителя', 
                'яблоко'
            ], 
        "В небе кружится, жужжит, мёд несёт, домой спешит": 
            [
                'шмель', 
                'оса', 
                'жук'
            ] , 
        "Летом серый, зимой белый, в лесу прячется умело": 
            [
                'волк', 
                'лиса', 
                'белка'
            ], 
        "Долговязый Тимошка бежит по дорожке":
            [
                'человек', 
                'палка', 
                'ручка'
            ],
        "Снег на полях, лёд на водах, вьюга гуляет. Когда это бывает?": 
            [
                'лето', 
                'весна', 
                'осень'
            ]
        }

    print('Начинается вторая игра')
    time.sleep(2)
    print('правила игры:')
    print('Игрокам задается загадка, их задача отгадать. После завершения игры, пользователю дают выбор кому отдать балл».')
    for i in sort_rating.keys():
        print('Игрок:', i)
        riddle = random.choice(list(dict_true.keys()))
        correct = dict_true[riddle]
        wrong = dict_false[riddle]
        del dict_true[riddle]
        del dict_false[riddle]
        print(f'Загадка: {riddle}')
        random_num = random.randint(1, 10)
        if random_num >= 1 and random_num <= 7:
            sort_rating[i] += 1
            print(f'игрок номер {i} угадал! Правильный ответ: {correct}')
        else:
            wrong_word = random.choice(wrong)
            print(f'игрок номер {i} не угадал! Неправильный ответ: {wrong_word}')
    print('баллы игроков', sort_rating)
    print('Пользователь, хочешь ли ты отдать кому-нибудь балл?')
    unswer = input('введите ответ')
    if unswer == 'да':
        name = input('введи имя этого игрока')
        sort_rating[name] += 1
    min_value = min(sort_rating.values())
    min_keys = [i for i, k in sort_rating.items() if k == min_value]
    if len(min_keys) > 1:
        loser = input('у некоторых игроков одинаковое количество минимальных баллов, введи имя того, кого хочешь выкинуть из игры:')
        del sort_rating[loser]
    else:
        del sort_rating[min_keys[0]]
    print(sort_rating)

 