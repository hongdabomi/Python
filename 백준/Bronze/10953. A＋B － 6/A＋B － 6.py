count = int(input())
answer = []
for i in range(count):
    a,b = map(int, input().split(','))
    answer.append(a+b)
for a in answer:
    print(a)