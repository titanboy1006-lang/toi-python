player,round = map(int,input().split())
players_speed = []
count = 0
for i in range(player):
    players_speed.append(int(input()))
sonic = min(players_speed)
finish_time = sonic * round
for i in players_speed:
    lap = finish_time / i

    if lap > round - 1:
        count += 1

print(count)