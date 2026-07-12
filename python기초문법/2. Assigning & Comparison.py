#2. Assigning & Comparison(할당 및 비교)
#아래 파이썬 코드의 결과 값을 True or False 값을 예상하고 아래 코딩영역에 작성하세요.

#연습 예제 1
# x = 15
# y = 25
# print(f'x == y : {x == y}')
# print(f'x is y : {x is y}')

x = 15
y = 25

print(f'x == y : {x == y}') #예상 : False
print(f'x is y : {x is y}')#예상 : False

#연습문제 2
# x = ['orange', 'banana', 'apple']
# y = x

# 코딩 영역
x = ['orange', 'banana', 'apple']
y = x

print(f'x == y : {x == y}') #예상 : True
print(f'x is y : {x is y}') #예상 : True

#연습문제3
x = ['orange', 'banana', 'apple']
y = ['orange', 'banana', 'apple']

print(f'x == y : {x == y}') #예상 : True
print(f'x is y : {x is y}') #예상 : False

#서로 주소값이 다르다는 걸 알 수 있음. -> 값은 같지만 객체는 다르다는 것.
print(f'x value, id : {x}, {hex(id(x))}') 
print(f'y value, id : {y}, {hex(id(y))}')
#많은 데이터를 품고 있는 어떤 리스트나 set, 집합 자료형 -> 하나의 변수에 선언을 해서 하나의 코딩에서 잘 활용하게 프로그래밍 하는게 좋음!

#is, not is -> 참조, 객체(same object)비교
# ==, != -> 값 비교
# 값, 참조가 같은 비교는 is 사용

# 같은 객체를 가리키고 있는지를 is, not is 를 통해서 확인하고 값 같은 것도 같다, 같지 않다를 정확하게 비교 연산자를 정확하게 사용할 줄 알아야됨