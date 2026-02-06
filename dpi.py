T = int(input())

for tc in range(1,T+1):
    N = int(input())

    # N * N 배열 생성
    # 숫자는 1~(N*N) 까지
    # for n in range(1,N*N+1)

    # 달팽이 숫자를 채워넣을 [0]으로 이루어진 N*N 배열
    arr = [[0]*N for _ in range(N)]

    # 우 하 좌 상
    dy = [0, 1, 0, -1]
    dx = [1, 0 ,-1, 0]

    # udlr의 인덱스 값은 count % 4 = [0, 1, 2, 3]
    put = 1
    count = 0

    # [y][x] 현재 위치

    y, x = 0, 0  # 시작 위치
    put = 1
    count = 0

    for _ in range(N*N):
        arr[y][x] = put
        put += 1

    # 다음 위치 계산 (현재 위치 기준)
        ny = y + dy[count % 4]
        nx = x + dx[count % 4]

    # 막혔으면 방향 바꾸고 다시 위치 계산
        if ny < 0 or ny >= N or nx < 0 or nx >= N or arr[ny][nx] != 0:
            count += 1
            ny = y + dy[count % 4]
            nx = x + dx[count % 4]

    # 위치 갱신
        y, x = ny, nx

    print(f'#{tc}')
    for y in range(N):
        print(' '.join(map(str, arr[y])))


    