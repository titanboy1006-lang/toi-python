car_sum = int(input())
car = []
for i in range(car_sum):
    p,v = map(int,input().split())
    car.append([p,v])

print(car)

max_v = 0
answer = 0

for p,v in reversed(car):
    if v < max_v:
        answer += 1
    else:
        max_v = v
print(answer)