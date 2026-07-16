# -x,y -> 2
#x,y -> 1
#x,-y -> 4
#-x,-y -> 3
x = int(input())
y = int(input())

if x > 0:
    if y >0:
        print(1)
    else:
        print(4)
if x < 0:
    if y >0:
        print(2)
    else:
        print(3)