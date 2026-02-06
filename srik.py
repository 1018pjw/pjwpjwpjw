arr = []
max_word = 0

for i in range(5):
    word = input()
    arr.append(word)
    if len(word) > max_word:
        max_word = len(word)


result = ''

for y in range(max_word):      # 세로
    for x in range(5):         # 가로
        if y < len(arr[x]):
            result += arr[x][y]

print(result)