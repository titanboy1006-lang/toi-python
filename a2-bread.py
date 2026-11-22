W,H,M,N = map(int,input().split())
Vcut = [0] + list(map(int,input().split())) + [W]
Hcut = [0] + list(map(int,input().split())) + [H]
bread_W = []
for i in range(len(Vcut)- 1):
    bread_w = Vcut[i + 1] - Vcut[i]
    bread_W.append(bread_w)
bread_H = []
for i in range(len(Hcut)-1):
    bread_h = Hcut[i + 1] - Hcut[i]
    bread_H.append(bread_h)
bread = []
for i in bread_W:
    for a in bread_H:
        area = i * a
        bread.append(area)
bread.sort(reverse=True)
print(bread[0],bread[1])
        