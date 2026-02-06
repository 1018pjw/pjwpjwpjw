# 가지고 있는 카드 수
N = int(input()) 
# 가지고 있는 카드 리스트
sg = list(map(int,input().split()))

# 비교할 카드 수
M = int(input())
# 비교할 카드 리스트
num = list(map(int,input().split()))

# 비교할 카드 수 만큼의 길이의 [00]
li = {}

for k in num:
    li[k] = 0

for s in sg:
    if s in li:
        li[s] += 1
    else:
        pass

print(*li.values())



