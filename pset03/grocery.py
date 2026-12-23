grocery = {}
while True:
    try:
        item = input().upper()
        if item in grocery:
            grocery[item] += 1
        else:
            grocery[item] = 1
    except EOFError:
        break

sort_list = dict(sorted(grocery.items()))
for item in sort_list:
    print(f"{sort_list[item]} {item}")
