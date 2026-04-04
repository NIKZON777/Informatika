# TODO решите задачу
import json  #Вводим библеотеку для работы с фалами json
def task(a) -> float:
    with open(a) as f:      # Открываем файл
        data = json.load(f)  #создаем словарь из данных файла
        z=[list(i.values()) for i in data]  # создаем список из значений словаря для удобной работы
        b =[c[0]*c[1] for c in z]   #считаем произведение score на weight

        return round(sum(b),3)   #Возвращаем округленную до трех знаков сумму 



print(task('input.json'))
