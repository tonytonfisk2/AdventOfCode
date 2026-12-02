with open('input.txt', 'r') as f:
    data = f.read().splitlines()

def day1():
    d_set = {}

    for i in range(len(data)):
        d_set[data[i]] = 0

    for i in range(len(data)):
        d_set[data[i]] += 1

    sort_items = dict(sorted(d_set.items(), key = lambda item: item[1]))

    l = list(sort_items)
    print(int(l[-1]) * int(l[-2]) * int(l[-3]))
    
    print(int(l[0]) * int(l[1]) * int(l[2]))

day1()