""" 
전역 변수 : 주로 변하지 않는 고정 값에 사용
지역 변수 사용 이유 : 지역변수는 함수 내에 로직 해결에 국한, 소멸주기 : 함수 실행 해제 시 
전역변수를 지역내에서 수정되는 것을 권장 X
""" 

#ex1
a = 10 # 젼역(글로벌) 변수 

def foo():
    #전역 변수 읽어오기
    print('Ex1>', a)
foo()

print('Ex1>', a)

#ex2
b =20

def bar():
    b = 30 #지역(로컬)변수
    
    #로컬변수를 읽기
    print('Ex2>', b) #함수 안에서 변수를 찾을 때 함수 안에서 먼저 같은 변수를 찾고 없으면 밖에서 찾는다. 
bar()

print('Ex2>',b) # 20이 나옴 -> 글로벌 변수이기 때문에 

#Ex3
# c = 40
# def foobar():
#     # c = c + 10
#     # c = 10
#     # c += 100
#     print('Ex3>', c)
# foobar()

""" 
UnboundLocalError: cannot access local variable 'c' where it is not associated with a value
에러 원인은 함수 안에 c = c+1처럼 c에 값을 대입하는 코드가 있어서, 파이썬은 함수 내부의 c를 지역변수로 판단

c = c+1
1. 오른쪽 c값을 먼저 읽음
2. c + 1을 계산함
3. 계산 결과를 왼쪽의 c에 저장함. 
지역변수 c에는 아직 값이 저장되지 않았기 때문에 에러 발생.

전역에 있는 값을 지역에서 어떤 특정한 예약어 없이는 수정할 수 있다. 
"""

#ex4

d = 50
def foobar2():
    global d #전역 변수를 글로벌이라는 예약어를 통해서 읽을 수 있고 쓰기도 가능함
    d = 60
    d += 100
    print('Ex4>', d)
    
foobar2()

#ex5(중요!!!)
#클로저, 데코레이터

def outer():
    e = 70 #함수가 실행이 끝나도 변수가 소멸되지 않고 가지고 있는 패턴을 이용해서 클로저 패턴에서 어떤 제네레이터, 코루틴,,,
    def inner():
        nonlocal e #이게 없으면 에러남!!
        e += 10
        print('Ex5>', e)
    return inner
in_test = outer() #클로저
in_test()
in_test()
in_test() #호출할 때마다 10씩 더해서 호출시마다 값이 증가함
""" 
UnboundLocalError: cannot access local variable 'e' where it is not associated with a value
에러남.
outer과 inner 변수끼리 수정이 안되고 있음
=> 수정하게 하는 방법은 nonlocal임!!

"""

#ex6
#모든 지역변수 출력하고 싶을 때
def func(var):
    x =10
    def printer():
        print('Ex6>', 'Printer Func Inner')
    print('Func Inner', locals())
    
func('Hi')
"""
출력값
Func Inner {'var': 'Hi', 'x': 10, 'printer': <function func.<locals>.printer at 0x000002738455D6F0>}

"""

#ex7
#모든 전역 변수 출력하고 싶을 때
print('Ex7>', globals())
test_variable = 100
globals()['test_variable'] = 100 #으로 해도 동일하게 출력됨
print('Ex7> ', globals())
#우리가 선언을 하면 파이써 내부적으로 딕셔너리형태로 

#Ex8(지역 -> 전역 변수 생성)
#변수를 생성할 때 자동화 할 수 있다는 것,변수를 대량으로 만들고 싶을 때
#구구단을 변수와 실제 곱셈의 값을 변수를 선언해서 값을 할당할 수 있는 걸 동적으로 다이나믹하게 말들 수 있음. 
for i in range(1,10):
    for k in range(1, 10):
        globals()['plus_{}_{}'.format(i,k)] = i + k #여기서는 덧셈으로 함
print(globals())
# print('Ex8>', plus_8_5)
# print('Ex8>', plus_4_2)