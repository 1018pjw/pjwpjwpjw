T = int(input())

for tc in range(1,T+1):
    # 아파트 주민 리스트
    h,w = map(int,input().split())
    apt = [list(map(int,input().split())) for _ in range(h)]

    # 블랙리스트
    bh,bw = map(int,input().split())
    blacklist = [list(map(int,input().split())) for _ in range(bh)]

 ##########################################################################

    is_blacklist = [0] * 100001

    # 블랙리스트 하나씩 보면서, 블랙리스트 체크
    for row in blacklist:
        for num in row:
            is_blacklist[num] = 1

    # 아파트를 보면서 블랙리스트가 몇 명인지 카운팅
    blacklist_count = 0

    for row in apt:
        for num in row:
            if is_blacklist[num]:
                blacklist_count += 1

    print(f'#{tc} {blacklist_count} {h*w - blacklist_count}')


    