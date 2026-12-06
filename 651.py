def count_visits():
    visits = 0
    visitors = set()
    login = input()
    while login != "0":
        visits += 1
        visitors.add(login)
        print(visits, len(visitors))
        login = input()
    print(0)


count_visits()
