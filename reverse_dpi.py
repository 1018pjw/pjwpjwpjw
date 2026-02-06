N, M = map(int, input().split())
arr = [input() for _ in range(N)]

color = ['W', 'B']

min_paint = 64  # 8*8 최대 색칠 횟수

# N×M에서 8x8 구간 반복
for start_y in range(N - 7):
    for start_x in range(M - 7):
        # 첫 칸 색깔
        for first_color in [0, 1]:
            paint_count = 0
            color_index = first_color

            # 8x8 구간 계산
            for y in range(start_y, start_y + 8):
                for x in range(start_x, start_x + 8):
                    ci = color_index if (y + x) % 2 == 0 else 1 - color_index
                    if arr[y][x] != color[ci]:
                        paint_count += 1

            if paint_count < min_paint:
                min_paint = paint_count

print(min_paint)
