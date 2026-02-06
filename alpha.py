word = input().lower()
count = {}

for i in range(len(word)):
    if word[i] not in count:
        count[word[i]] = 1
    else:
        count[word[i]] += 1

t = max(count.values())
result = [key for key, value in count.items() if value == t]

if len(result) > 1:
    print('?')
else:
    print(result[0].upper())

 