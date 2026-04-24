import funkshens
import time
import random
def create_board():
    board = []
    for i in range(3):
        st = []
        for j in range(3):
            st.append(' ')
        board.append(st)
    return board

def output(board):
    for i in range(3):
        for j in range(3):
            print(f'{board[i][j]}', end = '')
            if j < 2:
                print(' | ', end = '')
        print()
        if i < 2:
            print('---------')
    print()

# def random_xod():
#     stroka = random.randint(0, 2)
#     stolb = random.randint(0, 2)
#     return stroka, stolb

# def get_player(board, stroka, stolb, symbol):
#     if board[stroka][stolb] == ' ':
#         board[stroka][stolb] = symbol
#         return True
#     return False

def tri(board, symbol):
    for i in range(3):
        count_symbol = 0
        count_propusk = 0
        for j in range(3):
            if board[i][j] == symbol:
                count_symbol += 1
            if board[i][j] == ' ':
                count_propusk += 1
                empty = j
        if count_symbol == 2 and count_propusk == 1:
            return i, empty
    
    for i in range(3):
        count_symbol = 0
        count_propusk = 0
        for j in range(3):
            if board[j][i] == symbol:
                count_symbol += 1
            if board[j][i] == ' ':
                count_propusk += 1
                empty = j
        if count_symbol == 2 and count_propusk == 1:
            return empty, i
    
    count_symbol = 0
    count_propusk = 0

    for i in range(3):
        if board[i][i] == symbol:
            count_symbol += 1
        elif board[i][i] == ' ':
            count_propusk += 1
            empty = i
    
    if count_symbol == 2 and count_propusk == 1:
        return empty, empty
    count_symbol = 0
    count_propusk = 0

    for i in range(3):
        n = 3
        if board[i][n - i- 1] == symbol:
            count_symbol += 1
        elif board[i][n - i - 1] == ' ':
            count_propusk += 1
            empty = i      

    if count_symbol == 2 and count_propusk == 1:
        return empty, n - empty - 1
    return False

def tri_1(board, symbol):
    for i in range(3):
        empty_board = []
        count_symbol = 0
        count_propusk = 0
        for j in range(3):
            if board[i][j] == symbol:
                count_symbol += 1
            if board[i][j] == ' ':
                count_propusk += 1
                empty_board.append(j)
        if count_symbol == 1 and count_propusk == 2:
            return i, random.choice(empty_board)
    
    for i in range(3):
        empty_board = []
        count_symbol = 0
        count_propusk = 0
        for j in range(3):
            if board[j][i] == symbol:
                count_symbol += 1
            if board[j][i] == ' ':
                count_propusk += 1
                empty_board.append(j)
        if count_symbol == 1 and count_propusk == 2:
            return random.choice(empty_board), i
    
    count_symbol = 0
    count_propusk = 0
    empty_board = []

    for i in range(3):
        if board[i][i] == symbol:
            count_symbol += 1
        elif board[i][i] == ' ':
            count_propusk += 1
            empty_board.append(i)
    
    if count_symbol == 1 and count_propusk == 2:
        empty = random.choice(empty_board)
        return empty, empty
    count_symbol = 0
    count_propusk = 0
    empty_board = []

    for i in range(3):
        n = 3
        if board[i][n - i- 1] == symbol:
            count_symbol += 1
        elif board[i][n - i - 1] == ' ':
            count_propusk += 1
            empty_board.append(i)
            

    if count_symbol == 1 and count_propusk == 2:
        empty = random.choice(empty_board)
        return empty, n - empty - 1
        
    return False

def random_symbol(board):
    empty_list = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                empty_list.append(i)
                empty_list.append(j)
    if empty_list:
        return random.choice(empty_list)
    return False

def all_checks(board, symbol):
    znach = tri(board, symbol)
    if znach != False:
        board[znach[0]][znach[1]] = symbol
        return True
    if symbol == 'X' :
        prot = '0'
    else:
        prot = 'X'
    znach = tri(board, prot)
    if znach != False:
        board[znach[0]][znach[1]] = symbol
        return True
    znach = tri_1(board, symbol)
    if znach != False:
        board[znach[0]][znach[1]] = symbol
        return True
    znach = tri_1(board, prot)
    if znach != False:
        board[znach[0]][znach[1]] = symbol
        return True
    znach = random_symbol(board) 
    if znach != False:
        board[znach[0]][znach[1]] = symbol
        return True
    return False
    

def check_winner(board):
    #если вернулось 1 - выиграли крестики, 0 - выиграли нолики, -1 - ничья, 2 - продолжаем игру
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ':
            if board[i][0] == 'X':
                return 1
            else: return 0
    
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] != ' ':
            if board[0][j] == 'X':
                return 1
            else: return 0
    
    if board[0][0] == board[1][1] == board[2][2] != ' ':
        if board[0][0] == 'X': return 1
        else: return 0
    
    if board[0][2] == board[1][1] == board[2][0] != ' ':
        if board[0][2] == 'X': return 1
        else: return 0
    
    flag = True
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                flag = False
    
    if flag:
        return -1
    
    return 2



def fourth_game(sort_rating):
    print('Начинается четвертая игра')
    time.sleep(1)
    print('правила игры:')
    print('Два оставшихся игрока будут играть с пользователем в крестики-нолики. Пользователь будет выбирать кто играет за крестики и нолики')
    time.sleep(3)
    

    current_symbol = 'X'
    for i in sort_rating:
        board = create_board()
        output(board)
        print(f"в этом раунде ты играешь с игроком {i}")
        user = input("Введи за что ты будешь играть, введи либо X , либо 0:")
        if user == 'X':
            print("Ты играешь за крестики, твой противник за нолики")
            user_symbol = 'X'
            user1_symbol = '0'
        else:
            print("Ты играешь за нолики, твой противник за крестики")
            user_symbol = '0'
            user1_symbol = 'X'

        while True:
            output(board)
            if current_symbol == user_symbol:
                print('твой ход')
                while True:
                    try:
                        stroka = int(input('Ведите номер строки(0-2)'))
                        stolb = int(input('Введите номер столбца(0-2)'))
                        if stroka >= 0 and stroka <=2 and stolb >= 0 and stolb <= 2:
                            if board[stroka][stolb] == ' ':
                                board[stroka][stolb] = user
                                break
                            else: print('ячейка занята')
                        else: print("Введите цифру от 0 до 2")
                    except: 
                        print("Неверные кооординаты")
            else: 
                print('ход игрока')
                time.sleep(2)
                all_checks(board, user1_symbol)
        
            if check_winner(board) == 1:  
                if user_symbol == "X":
                    print('Ты победил')
                else:
                    print('игрок победил')
                    sort_rating[i] += 1
                output(board)
                break

            elif check_winner(board) == 0: 
                if user_symbol == "0":
                    print('Ты победил')
                
                else:
                    print('игрок победил')
                    sort_rating[i] += 1
                output(board)
                break

            elif check_winner(board) == -1: 
                print('Ничья')
                output(board)
                break
            time.sleep(3)
            if current_symbol == 'X':
                current_symbol = '0'
            else:
                current_symbol = 'X'
    funkshens.itogi(sort_rating)


   
    # output(board)
    # while True:
    #    if current_symbol == user_symbol:

        
    #     if all_checks(board, symbol) == False:
    #         if check_winner(board) == 1:  
    #             flag = 1
    #             print('Выиграли крестики')
    #             break
    #         elif check_winner(board) == 0: 
    #             flag = 0
    #             print('Победили нолики')
    #             break
    #         elif check_winner(board) == -1: 
    #             flag = -1
    #             print("Ничья")
    #             break
    #         if flag == -1:
    #             print('Кому отдать балл?') 
    # if flag == 1:
    #     print(f'Выиграл игрок {players["X"]}, игрок {players["0"]} проиграл')
    # if flag == 0:
    #     print(f'Выиграл игрок {players["0"]}, игрок {players["X"]} проиграл')

        











