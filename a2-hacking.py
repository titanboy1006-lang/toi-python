w,l,m,n = map(int,input().split())
box = w * l
for i in range(m, n + 1):
    area = (w % i) * (l % i)
    if area < box:
        box = area
print(box)