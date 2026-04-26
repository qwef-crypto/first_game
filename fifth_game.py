import time
import random

def output_game(turns):
    if turns < 6:
        print(' ', '_\n', '|')
    if turns <= 5:
        print('o')
    if turns <= 2:
        print("/|\ ")
    elif turns <= 3:
        print('/|')
    elif turns <= 4:
        print('|')
    if turns == 0:
        print('/\ ')
    elif turns <= 1:
        print('/') 
    
def open_user_word(secret, user_word, letter):
    new_word = ''
    for i in range(len(secret)):
        if secret[i] == letter:
            new_word += letter
        elif user_word[i] != '_':
            new_word += user_word[i]
        else:
            new_word += '_'
    return new_word

def fifth_game(sort_rating):
    print('Начинается пятая игра')
    time.sleep(1)
    print('правила игры:')
    time.sleep(1)
    print('Игрокам дается количество букв в слове, они должны отгадать слово, называя по одной букве, пока не будет достроена висельница ')
    time.sleep(4)

    game_list = ['питон', 'яблоко', 'солнце', "заяц"]
    secret = random.choice(game_list)
    turns = 6
    user_word = '_' * len(secret)
    used_letter = []
    print(f'Загаданное слово из {len(secret)} букв')
    while turns > 0:
        output_game(turns)
        print(user_word)
        
        letter = input('Введите букву:')
        open_user_word(secret, user_word, letter)
        # if letter in used_letter:
        #     print("Вы уже использовали эту букву")
        #     continue
        used_letter.append(letter)
        new_user_word = open_user_word(secret, user_word, letter)

        if new_user_word == user_word:
            print(f'буквы {letter} нет в слове')
            print(f'Осталось попыток: {turns}')
            turns -= 1
        else:
            print(f'Да! Буква {letter} есть в слове')
            user_word = new_user_word
        if '_' not in user_word:
            print('Вы угадали слово')
            break
    if turns == 0:
        print(f'вы проиграли эту игру. Загаданное слово было: {secret}')
        time.sleep(2)
        print('На этом игра завершена. Игрок не поступает в вуз')
    


