T = int(input()) # 테스트 케이스

for tc in range(1, T + 1):

    num_cards = int(input()) # 카드 수
    card = str(input()) # 카드 리스트
    count = {}

    for i in range(num_cards):
        if card[i] not in count: 
            count[card[i]] = 1

        else:
            count[card[i]] += 1

    max_count = max(count.values()) # 가장 많이 있는 카드 개수
    max_card = [key for key, value in count.items() if value == max_count] # 가장 많이 있는 카드 번호
    

    # tc: 케이스 번호, max(max_card): 카드 번호(중복 있으면 가장 큰 숫자), max_count: 카드 수
    print(f'#{tc} {max(max_card)} {max_count}')


