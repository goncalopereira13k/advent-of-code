list = []

with open("day1/input.txt") as f:
    for x in f:
        list.append(int(x))

appearances = {}

for i in list:
    if i not in appearances:
        appearances[i] = 0
    else:
        appearances[i] += 1

#high3 = sorted(appearances, key = appearances.get, reverse=True)[:3]

high3 = sorted(appearances, key = appearances.get)[:3]
result = high3[0] * high3[1] * high3[2] 
print(result)





