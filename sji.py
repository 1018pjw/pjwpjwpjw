N = int(input()) # 색종이 수

loc_list = [list(map(int,input().split())) for _ in range(N)]

# => [[3,7], [15,7], [5,2]]

# 100 * 100으로 이루어진 좌표
arr = [[0] * 100 for _ in range(100)]
square = 0 

for loc in loc_list:
    first_y = loc[0]
    first_x = loc[1]

    for y in range(10):
        for x in range(10):
            y_loc = first_y + y
            x_loc = first_x + x     

            arr[y_loc][x_loc] += 1   

for n in range(100):
    for m in range(100):
        if arr[n][m] != 0:
            square += 1

print(square)