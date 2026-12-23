f = open("17-345.txt", 'r')
ls = list(map(int, f.readlines()))
min52 = 10**10
max52 = 0
for i in ls:
    if i % 100 == 52:
        min52 = min(i, min52)
        max52 = max(i, max52)
r52 = max52 - min52
cnt = 0
max_sum = 0
for i in range(len(ls) - 1):
    if (ls[i] < r52 or ls[i+1] < r52) and (ls[i] >= r52 or ls[i+1] >= r52):
        cnt += 1
        max_sum = max(ls[i] + ls[i+1], max_sum)
print(cnt, max_sum)