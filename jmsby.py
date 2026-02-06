word = input()
word_list = []

for i in range(len(word)):
    pop_word = word[i:len(word)]
    if word == '':
        pass
    word_list.append(pop_word)

word_list.sort()

for n in range(len(word_list)):
    print(word_list[n])
