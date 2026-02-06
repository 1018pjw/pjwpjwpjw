T = int(input())

for tc in range(1,T+1):
    N, M = map(int,input().split())
    arr = [list(map(int,input().split())) for _ in range(N)]
    moq = 0
    max_moq = 0

    for y in range(M-1,N):
        for x in range(M-1,N):
            hit = arr[y][x]

            count = 0
            for n in range(M):
                for m in range(M):
                    count += arr[y-n][x-m]

                if count > max_moq:
                    max_moq = count

    print(f'#{tc} {max_moq}')

