H,W = map(int,input().split())

# H * W 구름 Matrix 입력
arr = [list(input()) for _ in range(H)]

# 시간을 표시할 H*W Matrix
time = [[-1] * W for _ in range(H)]

# arr[x][y]: x행, y열

for y in range(H):
    for x in range(W):
        if arr[y][x] == 'c':
            time[y][x] = 0
        else:
            if x > 0 and time[y][x-1] != -1:
                time[y][x] = time[y][x-1] + 1

for row in time:
    print(*row)
