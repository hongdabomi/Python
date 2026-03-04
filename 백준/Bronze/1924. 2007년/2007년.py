x,y = map(int, input().split())
a=["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT"]
m = [0,31,28,31,30,31,30,31,31,30,31,30,31]
answer = 0
for i in range(1, x):
    answer+=m[i]
answer+=y
print(a[answer%7])
