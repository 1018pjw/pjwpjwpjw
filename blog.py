N,X = map(int,input().split())
days = list(map(int,input().split()))


visit = sum(days[:X])
max_visit = visit
max_day = 1

for i in range(N-X):
    visit = visit - days[i] + days[i+X]

    if max_visit < visit:
        max_visit = visit
        max_day = 1

    elif visit == max_visit:
        max_day += 1


if max_visit == 0:
    print('SAD')
else:
    print(max_visit)
    print(max_day)













