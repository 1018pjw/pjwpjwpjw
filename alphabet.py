# index = ord(ch) - ord('a') 

T = int(input())

for tc in range(1,T+1):
    for _ in range(T):
        sen = input()
        alpha = [0] * 26

        for n in range(len(sen)):
            alpha[ord(sen[n]) - ord('a')] += 1

    print(alpha)