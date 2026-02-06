T = 10

for tc in range(1, T + 1):
    _ = int(input())  # 테스트케이스 번호
    arr = [list(map(int, input().split())) for _ in range(100)]

    answer = 0

    # 출발점 찾기
    for start_x in range(100):
        if arr[0][start_x] != 1:
            continue

        x = start_x
        y = 0

        # 아래로 이동
        while y < 99:
            # 오른쪽
            # y,x+1(한 칸 오른쪽)의 값이 1일 때까지 진행
            if x < 99 and arr[y][x + 1] == 1:
                while x < 99 and arr[y][x + 1] == 1:
                    x += 1
                y += 1

            # 왼쪽
            # y,x-1(한 칸 왼쪽)의 값이 1일 때까지 진행
            elif x > 0 and arr[y][x - 1] == 1:
                while x > 0 and arr[y][x - 1] == 1:
                    x -= 1
                y += 1

            # 아래
            else:
                y += 1

        # 도착지 확인
        if arr[99][x] == 2:
            answer = start_x
            break

    print(f"#{tc} {answer}")
