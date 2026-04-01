def find_common_participants(a,b,c = ","):
    a_fixed = a.split(c)
    b_fixed = b.split(c)
    c_tog = []
    for i in a_fixed:
        if i in b_fixed:
            c_tog += [i]
    return sorted(c_tog)
participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"
print(find_common_participants(participants_first_group,participants_second_group,"|"))

# TODO Провеьте работу функции с разделителем отличным от запятой

