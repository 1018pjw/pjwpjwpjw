word = input()

perisic = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']
rakitic = 0
modric = ''
i = 0

while i < len(word):
    # dz= 먼저 확인 (3글자)
    if i + 2 < len(word) and word[i:i+3] == 'dz=':
        rakitic += 1
        i += 3
    # 나머지 크로아티아 알파벳 (2글자)
    elif i + 1 < len(word) and word[i:i+2] in perisic:
        rakitic += 1
        i += 2
    # 일반 알파벳
    else:
        rakitic += 1
        i += 1

print(rakitic)


