T = 10

for tc in range(1,T+1):
    
    arr = [list(map(int,input().split())) for _ in range(100)]

    arr = [0] * 10000
    
    sum = 0

    for i in range(100):
        sum += arr[i][i] 
        sum += arr[i][99-i]

    print(sum)    
