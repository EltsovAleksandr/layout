# 0 - вывести кол-во задач
# 1 - добавить задачу
# 2 - удалить задачу
# 3 - показать весь список задач


d = {}


def manager():
    print("""Список команд:
	0 - вывести кол-во задач
	1 - добавить задачу
	2 - удалить задачу
	3 - показать весь список задач
	4 - выход
	""")
    action = int(input("Введите команду: "))

    if action == 0:
        print(len(d))
        manager()
    elif action == 1:
        task = input("Введи задачу: ")
        if task.lower() in d:
            print("Такая задача уже существует")
            manager()
        else:
            d[task.lower()] = task
            print("Ваша задача добавлена всего задач", len(d))
            manager()
    elif action == 2:
        print("Список задач для удаления: ", list(d.keys()))
        task = input("Введи задачу, которую хотите удалить: ")
        try:
            d[task.lower()]
        except KeyError:
            print("Не корректно ввели задачу")
            manager()
        else:
            del d[task.lower()]
            print("Задача", task, "удалена")
            manager()
    elif action == 3:
        print("Ваш список задач", *d.keys())
        manager()
    elif action == 4:
        print("Вышли из программы")
        return d
    else:
        print("Такой команды не существует")
        x = input("Желаете продолжить? (yes/no")
        if x.lower() == "yes":
            manager()
        else:
            print("Окей выходим из программы")
            return d


f = manager()
q = manager()
numbers = [1, 2, 3, 4, 5]
