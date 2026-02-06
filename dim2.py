import sys
sys.stdin = open("input.txt", "r")

# 1. 입력
N = int(input()) # 2차원 배열의 크기 N*N
arr = [list(map(int,input().split())) for _ in range(N)] # 2차원 배열 입력받기

# 2. 가로부터 접근
for y in range(N):
    for x in range(N):
        print(arr[x][y],end=' ')
    print()

print()
print()


for x in range(N):
    for y in range(N):
        print(arr[y][x],end=' ')
    print()

# 3. 세로부터 접근


# 4. 대각선 접근




###########################################

T = int(input())

for tc in range(1,T+1):
    N = int(input())
    arr = [list(map(int,input().split())) for _ in range(N)]

    for y in range(N):
        for x in range(N):
            print(arr[y][x],end=' ')
        print()

    