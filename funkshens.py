
def output_reting(rating):
    # Функция items превращает список в картеж, с помощью параметра key каждый элемент передается в функцию lambda,
    # которая вернет значение по котому будет сортировка 
    sort_rating = sorted(rating.items(), key = lambda x: x[1]) 
    for i in sort_rating:
        print(f"Имя игрока: {i}, баллы: {sort_rating[i]}")