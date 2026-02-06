T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    numbers = list(map(int, list(input())))
    
    # 카운팅 리스트 선언
    counting = [0] * 10  # 숫자: 0~9

    # 숫자를 카운팅
    for num in numbers:
        counting[num] += 1

    # 가장 많은 카드의 숫자와 장 수
    max_count = 0   # 카운팅값 중 하나
    max_number = 0  # 인덱스 중 하나

    for i in range(10):
        if counting[i] >= max_count:
            max_count = counting[i]
            max_number = i

    print(f'#{tc} {max_number} {max_count}')