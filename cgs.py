T = int(input())

for tc in range(1,T+1):
    n = int(input())
    cost = list(map(int,input().split()))
    p = int(input())

    # 변화량 delta, n개 길이의 list
    ad_cost = [0] * n
    
    # [0] * (n+1)로 해서 for range문 안에 if-else 안써도 됨
    # n+1번째는 실제로 사용하지 않는 인덱스

    for _ in range(p):
        # a: 시작 번호, b: 끝 번호, c: 추가 요금
        a,b,c = map(int,input().split())
        # delta: 시작 번호 + 추가 요금
        ad_cost[a] += c
        # delta: (끝+1) 번호 - 추가 요금
        if b + 1 >= n:
            pass
        else:
            ad_cost[b+1] -= c

    # 인덱스 별 변화량
    # delta에 누적하면서 현재 시점의 변화량 수정
    
    delta = 0

    for i in range(len(ad_cost)):
        delta += ad_cost[i]
        cost[i] += delta

    print(f'#{tc}', end=' ')

    for n in range(len(cost)):
        print(cost[n],end = ' ')

    print()



    # print(f'#{tc}', *arr)
    # print(f'#{tc} {" ".join(map(str, arr))}')

