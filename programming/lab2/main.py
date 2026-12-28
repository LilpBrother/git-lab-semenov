import os


def count_words(filename):
    """Читает текст из файла, считает частоты слов и выводит самые частые."""
    # проверяем, что файл существует
    if not os.path.exists(filename):
        print('Файл не найден:', filename)
        return

    # читаем весь текст целиком
    f = open(filename, 'r', encoding='utf-8')
    text = f.read()
    f.close()

    # разбиваем текст на слова
    words = text.split()

    # считаем частоты слов в словаре
    counts = {}
    for w in words:
        if w in counts:
            counts[w] = counts[w] + 1
        else:
            counts[w] = 1

    if len(counts) == 0:
        print('Текст пуст — слов нет.')
        return

    # находим максимальную частоту
    max_count = 0
    for w in counts:
        if counts[w] > max_count:
            max_count = counts[w]

    # собираем все слова с максимальной частотой
    most_frequent = []
    for w in counts:
        if counts[w] == max_count:
            most_frequent.append(w)

    # сортируем по алфавиту
    most_frequent.sort()

    # выводим результат
    print('Самое частое слово (частые слова):')
    for w in most_frequent:
        print(w, '-', max_count, 'раз')


# запуск
count_words('text.txt')
