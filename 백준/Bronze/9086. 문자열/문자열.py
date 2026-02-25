T = int(input())
answer = []
for i in range(T):
    a = input()
    answer.append(a[0]+a[-1])
for j in answer:
    print(j)