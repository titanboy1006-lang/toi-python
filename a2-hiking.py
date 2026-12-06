number,trip = map(int,input().split())
min_mountain = 0
max_mountain = 0
for i in range(number):
    h = int(input())

    if h % 3 == 0 and h % 4 == 0:
        distance1 = (h // 3) * 10
        distance2 = (h // 4) * 10

        min_mountain += min(distance1, distance2)
        max_mountain += max(distance1, distance2)
    
    elif  h % 3 == 0:
        distance = (h // 3) * 10
        min_mountain += distance
        max_mountain += distance

    elif h % 4 == 0:
        distance = (h // 4) * 10
        min_mountain += distance
        max_mountain += distance



print(trip - min_mountain,trip - max_mountain)
