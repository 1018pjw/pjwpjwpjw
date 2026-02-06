T = int(input())
mirror = {'q': 'p', 'p': 'q', 'b': 'd', 'd': 'b'}

for tc in range(1, T+1):
    sen = input()
    result = []

    for ch in reversed(sen):
        result.append(mirror[ch])

    print(f'#{tc} {"".join(result)}')
