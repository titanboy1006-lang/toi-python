shop = int(input())
number = list(map(int,input().split()))
final = set()
for i in range(shop):
    total  = 0

    for end in range(i,shop):
        total += number[end]
        final.add(total)
print(len(final))