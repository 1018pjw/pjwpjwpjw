T = int(input())
 
for tc in range(1,T+1):
     
    # 아파트
    H, W = map(int,input().split())
    matrix = [list(map(int,input().split())) for _ in range(H)]
 
    # 블랙리스트
    bh, bw = map(int,input().split())
    b_matrix = [list(map(int,input().split())) for _ in range(bh)]

 ##########################################################################
    
    people_list = []
    black_list = set()
 
    for p in matrix:
            for q in p:
                people_list.append(q)
 
    for a in range(len(b_matrix)):
         for b in b_matrix[a]:
              black_list.add(b)
 
    black_list = list(black_list)
 
    b_count = 0
 
    for x in range(len(black_list)):
         for y in range(len(people_list)):
              if black_list[x] == people_list[y]:
                   b_count += 1
 
    print(f'#{tc} {b_count} {H*W-b_count}')