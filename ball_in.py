N, M = map(int,input().split())

# N개의 바구니 생성
arr = []

for i in range(1,N+1):
    arr.append(i)

# N개의 바구니 생성
arr = [i for i in range(1,N+1)]

# 공 바꾸기 M번
for _ in range(M):
    x, y = map(int,input().split())
    arr[x-1], arr[y-1] = arr[y-1], arr[x-1]

print(*arr)

