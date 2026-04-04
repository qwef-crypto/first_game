import random
def second_game(sort_rating, dict_true, dict_false):
    print('Начинается вторая игра')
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
            wrong = random.choice(wrong)
            print(f'игрок номер {i} не угадал! Неправильный ответ: {wrong}')

 