n,m = map(str,input().split())

r_n = n[::-1]
r_m = m[::-1]

if int(r_n) > int(r_m):
    print(r_n)

elif int(r_n) < int(r_m):
    print(r_m)