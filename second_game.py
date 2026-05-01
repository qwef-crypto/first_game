import random
import time
import funkshens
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
    time.sleep(1)
    print('Игрокам задается загадка, их задача отгадать. После завершения игры, пользователю дают выбор кому отдать балл».')
    time.sleep(3)
    for i in sort_rating.keys():
        print('Игрок:', i)
        time.sleep(2)
        riddle = random.choice(list(dict_true.keys()))
        correct = dict_true[riddle]
        wrong = dict_false[riddle]
        del dict_true[riddle]
        del dict_false[riddle]
        print(f'Загадка: {riddle}')
        time.sleep(5)
        random_num = random.randint(1, 10)
        if random_num >= 1 and random_num <= 7:
            sort_rating[i] += 1
            print(f'игрок {i} угадал! Правильный ответ: {correct}')
            time.sleep(2)
        else:
            wrong_word = random.choice(wrong)
            time.sleep(2)
            print(f'игрок {i} не угадал!Неправильный ответ: {wrong_word}. Правильный ответ: {correct}')
    funkshens.itogi(sort_rating)

 