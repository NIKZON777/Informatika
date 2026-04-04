# TODO импортировать необходимые молули
import csv
import json


INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    # TODO считать содержимое csv файла

    with open(INPUT_FILENAME, 'r') as csv_file:

        csv_reader = csv.DictReader(csv_file) # с помощью DictReader автоматически берем первую строку как название столбцов
        data = [] # пустой список для результатов

        for row in csv_reader:
            data+= [row]  # добавляю этот словарь в список

    # TODO Сериализовать в файл с отступами равными 4

    with open(OUTPUT_FILENAME, 'w') as json_file:  # открываю джсон файл на запись, если нету создасться автоматически



        json.dump(data, json_file, indent=4)  # метод dump преобразует питоновский список в джсон строку, indent=4 делает  отступы равные 4


if __name__ == '__main__':
    # Нужно для проверки
    task()


    with open(OUTPUT_FILENAME) as output_f:  # после того как файл создался, открываю и вывожу на экран
        for line in output_f:
            print(line, end="")
