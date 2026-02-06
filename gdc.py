N = int(input())
word_list = []


for _ in range(N):
    word = input()
    word_list.append(word)

# 그룹 단어 개수
word_count = 0

for w in word_list:
    compare = []
    for l in range(len(w)):
        if w[l] not in compare:
            compare.append(w[l])
            
        elif w[l] in compare:
            if w[l] == compare[len(compare)-1]:
                compare.append(w[l])
            else:
                pass


    # 입력 단어의 길이와 그룹 단어의 길이가 같으면 count += 1
    if len(w) == len(compare):
        word_count += 1
            
print(word_count)


