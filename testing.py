T = int(input())
for tc in range(1, T+1):

    str1 = input()
    str2 = input()

    str1 = list(set(str1))   # 중복 제거

    count_dict = {}

    # 1️⃣ 초기화만 (카운트 X)
    for s in str1:
        count_dict[s] = 0

    # 2️⃣ 실제 등장 횟수 세기
    for s in range(len(str2)):
        if str2[s] in count_dict:
            count_dict[str2[s]] += 1

    max_count = max(count_dict.values())
    print(f'#{tc} {max_count}')
