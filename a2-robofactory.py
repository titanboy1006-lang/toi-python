
HW,HB,BW,BB = map(int,input().split())
x,y = map(int,input().split())
answer = 0
for white in range(min(HW,BW)+ 1):
    for black in range(min(HB,BB)+ 1):
        robot = white + black

        if robot > x:
            continue

        robot_whiteblack = min(HW - white,BB- black)
        robot_blackwhite = min(HB - black,BW- white)
        different = min(robot_blackwhite + robot_whiteblack,y)
        total = different + robot
        if total > answer:
            answer = total
print(answer)