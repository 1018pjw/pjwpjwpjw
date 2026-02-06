T = int(input())
for tc in range(1,T+1):
    
    str1 = input() # 문자열
    str2 = input()

    str1 = list(set(str1)) # str1에 있는 문자열 종합 후 중복 제거

    count_dict = {}

    for s in str1:
        count_dict[s] = 0

    for s in range(len(str2)):
        if str2[s] in str1:
            if str2[s] in count_dict:
                count_dict[str2[s]] += 1


    max_count = max(count_dict.values())
    
    print(f'#{tc} {max_count}')
