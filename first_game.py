import operator
import random
def first_game(sort_rating):
    print('Начинается первая игра')
    print('правила игры:')
    print('На экране появляются по одному несколько примеров. Задача игроков дать правильный ответ. " \
        "Пользователь может дать +1 балл тому, кто быстрее всего отвечал.')
    for key in sort_rating.keys():
        print('Игрок:', key)
        string_task = input('введи строчку с математическим примером без пробелов, при в' \
        'воде можно использовать: * , /, //, **, +, -, %')
        
        while check(string_task) == False:
            string_task = input("выполни корректный ввод")
        rez = Polish_notation(string_task)

        while True:
            wrong_num = random.randint(1, 100)
            if wrong_num != rez:
                break
        random_num = random.randint(1, 10)
        if random_num >= 1 and random_num <= 7:
            sort_rating[key] += 1
            print(rez)
            print(f'игрок номер {key} дал правильный ответ!')
            
        else:
            print(wrong_num)
            print('Неправильный ответ')
            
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
    


        


def check(string_task):
    for i in string_task:
        if not(i.isdigit() or i == "*" or i == '/' or i == '+' or i == '-' or i == '%'):
            return False
    string_task = string_task.replace('**', '!')
    string_task = string_task.replace('//', '!')
    string_task = string_task.replace('/', '!')
    string_task = string_task.replace('*', '!')
    string_task = string_task.replace('+', '!')
    string_task = string_task.replace('-', '!')
    string_task = string_task.replace('%', '!')
    if string_task[0] == '!' or string_task[-1] == '!' or '!!' in string_task:
        return False
    else: return True


def Polish_notation(string_task):
    stack_digit = []
    stack_word = []
    stack_prior = {'**': 3, '*': 2, '//': 2, '/': 2, '%': 2, '+': 1, '-': 1}
    i = 0
    
    while i < len(string_task):
        str_digit = ""
        
        while i < len(string_task) and string_task[i].isdigit():
            str_digit = str_digit + string_task[i]
            i += 1
        
        if str_digit != '':
            stack_digit.append(int(str_digit))
        elif i < len(string_task):
            operator = ''
            if string_task[i] == '*' and string_task[i + 1] == '*':
                i += 1
                operator = '**'
            elif string_task[i] == '/' and string_task[i + 1] == '/':
                i+= 1
                operator = '//'
            else: operator = string_task[i]
            if len(stack_word) == 0:
                stack_word.append(operator)
            elif stack_prior[operator] < stack_prior[stack_word[-1]]:
                stack_digit.append(stack_word[-1])
                del stack_word[-1]
                stack_word.append(operator)
            else : stack_word.append(operator)
            i += 1

        
    
    while len(stack_word) != 0:
        stack_digit.append(stack_word[-1])
        del stack_word[-1]
    stack_new = []
    for i in stack_digit:
        if str(i).isdigit():
            stack_new.append(i)
        else:
            
            znak = i
            rez = Move(stack_new, znak)
            del stack_new[-1]
            del stack_new[-1]
            stack_new.append(rez)
    return stack_new[0]
            



def Move(stack_new, znak):

    if znak == '**':
        rez = stack_new[-1] ** stack_new[-2]
    elif znak == '*':
        rez = stack_new[-1] * stack_new[-2]
    elif znak == '//':
        rez=stack_new[-1] // stack_new[-2]
    elif znak == '/':
        rez = stack_new[-1] / stack_new[-2]
    elif znak == '%':
        rez = stack_new[-1] % stack_new[-2]
    elif znak == '+':
        rez = stack_new[-1] + stack_new[-2]
    elif znak == '-':
        rez = stack_new[-1] - stack_new[-2]
    return rez
    
    
    



        




            
        
            
  
  
    


    
    
    









