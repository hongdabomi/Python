count = int(input())
answer = []

for i in range(count):
    A,B = map(int,input().split())
    answer.append(A+B)
    
for a in answer:
    print(a)