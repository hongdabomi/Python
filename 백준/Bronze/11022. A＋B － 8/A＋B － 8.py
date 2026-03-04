T = int(input())
answer = []
for i in range(T):
    a, b = map(int, input().split())
    answer.append((a,b,a+b))
    
for i in range(T):
    a,b,c = answer[i]
    print(f'Case #{i+1}: {a} + {b} = {c}')