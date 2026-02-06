T = int(input())

for tc in range(1,T+1):
    num = int(input()) # 소인수분해 할 숫자 입력

    divide_list = [2,3,5,7,11] # 인수 목록
    divided = {}
    # num을 divide_list[0]

    for n in divide_list: # n = 2,3,5,7,11 순서로
        c = 0
        while type(num) != float:
            num = num / n
            if c == 0:
                divided[n] = 1
                continue
            divided[n] += 1


    # num을 2,3,5,7,9로 나눴을 때, 나누어 떨어져야함(정수형)
    print(f'{tc} {divided[2]} {divided[3]}')