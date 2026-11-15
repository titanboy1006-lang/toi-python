L,N = map(int,input().split())
remainings = L
for i in range(1,L+1):
    orange = i*i
    if N >= orange:
        N -= orange
        remainings -= 1
print(remainings)
