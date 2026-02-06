T = 10

for tc in range(1,T+1):
    arr = [list(map(int,input().split)) for _ in range(100)]
    sum = 0

    for y in range(100):
        for x in range(100):
            if x == y:
                sum += arr[y][x]
                
    print(sum)
