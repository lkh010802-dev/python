# 함수(funcion)기능: 특정 기능을 수행하는 코드를 모아놓은 코드 영역
# 예를 들어 로그인함수(=로그인기능 코드들,) 회원가입함수(=회원가입기능 코드들), max함수 = 최대값을 구해주는 기능 코드들
# 특정기능을 작성한 코드 영역만들고 필요할 때마다 호출call하여 코드가 실행되도록
# 파이썬 함수의 종류
#1. 표준(내장)함수: 이미 파이썬에서 만들어서 내장해 놓은 함수들 print(),input(),len(),
#2. 외부함수: 기존 개발자 또는 업체에서 만들어 라이브러리형태로 제공하는 함수 사용하려면 import,라는 키워드로 불러서 사용
#3. 개발자 정의 함수

# 코드가 써있는 영역을 구분하기 위해 보통 기능의 이름을 영어로 작성(변수이름을 명명하는 규칙과 같다. 보통 변수는 명사형단어,함수는 동사영어)
# 이름(식별자)옆에 소괄호()가 반드시 있어야 함다. 이를 통해 변수명과 구별이 가능하다.
# age < -- 변수
# login() <-- 함수

# 파이썬은 영역을 구분할 때 들여쓰기를 통해 소속을 구분한다. 다른 언어들은{} 중괄호 이용
# 

# 1. 함수 정의 문법def[define]
def show():
    print('show function')
    # 이 영역한에 여러줄 코드 가능하다.
    print('aaa')
# 함수를 만들었다고 실행되지 않는다. 특정 기능을 사용하겠다고 호출해야함 함수 영역의 코드가 실행된다.
#1.1 함수호출
show()
#1.2 여러번 호출 가능
show()
print('Hello')
show()
#-----------------------------------

#함수의 출력문이 매번 같은 글씨가 출력되니 내가 전달할 값을 출력해주는 함수를 만들기

#2.함수에 값을 전달(파라미터 이용)
def show_name(name):# 파라미터 == 매게변수(전달받는 값)
    print('welcome',name)
# 함수를 호출하면서 파라미터에 값을 전달
show_name('sam')
show_name('robin')
print()

# 매개 변수는 2개이상일 수도 있다.
def output(a,b):
    print('a:',a)
    print('b:',b)

output(10,20)
# output(100) TypeError: output() missing 1 required positional argument: 'b'
# output(100,200,300) #error

# 결국, 파라미터의 개수만큼 값 전달해야한다.
# 경우에 따라서는 값 전달하지 않으면 기본값을 보여주고 싶을 수도 있다.
# 함수의 파라미터에 기본값(default value)를 지정해 놓을 수 있다.

#3. 함수 파라미터의 default value지정
def display(a=1,b=2):
    print('a:',a)
    print('b:',b)
display(100,200)
display(100)
display()
display(b=400) # 파라미터를 선택해서 값 전달이 가능하다.
print()

#기능을 만들다 보면 전달값이 몇개일지 미리 특정하기 어려운 경우 [ 전달받은 모든값을 출력, 또는 모든값들의 총함, 값들중 최대값을 구하던지]
# 해결하는 방법) 리스트로 값들을 전달 받기
def cal_total(number_list):
    print('전달받은 값들의 총합은:',sum(number_list))

cal_total([10,20])
cal_total([30,20,40])
# 이 함수는 반드시 리스트로 묶어서 값들을 전달해야만 한다.
# cal_total(100,100,100) error

#4. 가변 파라미터 개수제한 없이 값 전달 자동으로 list형태도 받게 된다(단 값을 전달하는)
def nice(*values):
    print('전달받은 값들의 개수:',len(values))
    # 개별값을 반복문으로 출력이 가능
    for i in values:
        print(i)
#값 전달의 개수를 다르게 호출하기
nice()
nice(10)
nice(10,30)
nice(30,20,50,40)
print()

# 대표적으로 파이썬에서 제공되는 표준함수 중에서 min(),max() 함수가 가변 파라미터를 사용
m=max(10,20,30,403)
print(m)

print()
#---------------------------------------------------------
#5. 같은 이름의 함수를 또 정의하면 기존 함수를 덮어 쓴다.
def output(a):
    print('다시 만든 output a:',a)

output(100)
# 위에서 만들었던 파라미터 2개짜리 output함수를 호출하려고 하면 에러가 난다.
# output(100,200) = error
print()

# 파이썬에서 이미 만들어서 제공하는 표준(내장)함수와 같은 이름의 함수를 정의하면 표준 함수는 사용불가
def max():
    print('내가만든max()함수')
max()
# max(10,20,30) #최대값 구해주는 표준함수가 사용이 안된다.TypeError: max() takes 0 positional arguments but 3 were given

# 변수 이름을 정할때 조심해야한다. 표준함수명을 써서 문제가 되는 경우도 있다. 
min = 1000 # 표준함수 min()을 변수면으로 덮었다.
print(min)
# min(1000,20003,000)#표준함수 min() 발동되지 않는다.TypeError: 'int' object is not callable
# 그래서 변수명을 정할 때 의심되면 _value와 같은 접미사를 붙이는 것이 좋다 max_value,min_value,,
#------------------------------------

# 함수를 정의하는 코드 보다 호출하는 코드를 먼저 쓰면? 에러이다.
# ggg() error

def ggg():
    print('ggg함수')
    #---------------------------------------------------------

#6. 리턴을 하는 함수 -- 함수 안에서 print()로 출력하는 것이 아니고 실행(연산) 결과를 함수를 호출하는 쪽으로 되돌려 주는 문법 return
def aaa():
    return 100 
num =aaa()
print(num)

num2 = aaa()
print(num2)

# 당연히 리턴값은 정수외에 어떤 자료형이든 가능하다.
def bbb():
    return 'hello'

s = bbb()
print(s)

# input,max,min모두 return울 해주는 함수였다.

# 매번 같은 값을 retrun받으면 별도의 쓰임이 없어 의미를 가진 기능으로 만들기 위해서
# 전달받은 값 2개를 더해서 결과를 반환하는 기능을 만들어 보자
def add(x,y):
    z = x+y
    return z

num = add(3,5)
print(num)
num = add(30,58)
print(num)
print()

# 함수를 쓰는 활용) 두 정수를 전달받어 두수의 차를 계산하여 그 값을 리터해주는 기능(단, 음수가 나오지 않도록)
def suvtract(x,y):
    if x > y:
        return x-y
    else:
        return y-x
num = suvtract(3,5)
print(num)

num = suvtract(5,3)
print(num)

num =3-5
print(num)

num = 5-3
print(num)
print()

#6.1 함수안에서 return키워드를 만나면 함수의 실행은 멈춘다. 함수의 작업을 종료하는 목적으로 활용한다.
def aaa():
    print('aaa function')
    return # 리턴 값이 없어도 돌아간다.
    print('hello')
    return

aaa()

# 활용사례: 특정 조건에서 함수 종료하기
# print(10/0) # 연산불가판정ZeroDivisionError: division by zero

# 두 정수를 받아 나눗셈의 결과를 출력해주는 기능함수 만들기
def divide(a,b):
    if b == 0 :
        print('0으로 나눗셈 못한다')
        return
    print('나눗셈의 결과:',a/b)
divide(10,2)
divide(10,0) # 조치가 없으면 에러
print()


#6.2 return 값이 없는 함수의 리턴을 받아보면? None
def bbb():
    print('bbb function')

m=bbb()
print(m)
print()

#6.3 return값은 원래1개만 가능하다 근데 여러개가 가능한 걱처럼 보인다.
def ccc():
    print('ccc function')
    return 100,200,300 # 자동으로 ()로 묶은 Tuple 1개가 리턴이 된다.
# 함수의 리턴이 3개니까 변수도 3개로 차레대로 받기 가능

n1,n2,n3 = ccc() # 튜플 덩어리의 요소를 분해하여 받을 수 있었다.

print(n1)
print(n2)
print(n3)
print()

nnn = ccc()
print(nnn)

#튜플의 요소를 분해할 때 변수의 개수가 맞지 않으면 에러
# n1,n2 = ccc() # error

#6.4 return값 여러개의 자료형이 달라도 상관없다
def ddd():
    return 100,3.24,True,'good' # 자동 Tuple
v=ddd()
print(v)
print()
#--------------------------------------------

#[추가] 전역변수(global variable)와 지역변수(local variable)에 대한 이해
# 함수안에 만든 변수를 지역변수라고 부른다.

def hhh():
    age = 20 # 이곳에서 처음 등장한 변수, 첫생성 이변수를 지역 변수라고 부른다.
    print(age)

hhh()
# print(age) # 지역변수를 그 함수 지역 밖에서 사용할 수 없다.
name = 'sam' #함수 밖에 있는 변수는 전역변수(이 문서 전체에서 인식 가능한 변수)

def sss():
    print("name:",name)
sss()
print("이름:",name)
print()

# 전역변수 사용만 하는 것이 아니라 변경을 시도하면 
# 더이상 전역변수가 아니라 새로운 지역변수를 만들어 낸다.

def ttt():
    name = 'robin' # 값을 변경하는 순간 name은 새로운 지역변수가 된다.
    print("ttt:",name)
ttt()
print('함수 밖:',name)
print()

# 만약 함수 지역 안에서 전역변수의 값 변경을 시도하고 싶다면, global키워드 필요
def rrr():
    # print(name) # error 그로벌보다 먼저 사용해서
    global name #이 영역안에서 name은 gloval전역변수를 사용허겠다는 선언(무조건 함수의 첫 줄에 있어랴 한다, 변수 선언보다 먼저)
    name='park'# 전역변수로 인식
    print('rrr:',name)

rrr()
print("함수 밖:",name)
print()
#------------------------------------------------------------------

#7. 재귀함수 recursive call -함수안에서 다른 함수를 호출 가능, 본인 함수안에서 본인함수를 다시 호출 가능,
def ggg():
    print("ggg dunction")

def iii():
    print('this is iii function')
    ggg() # 함수 안에서 다른함수 호출
    print('iii function end')

iii()
print()

# 함수안에서 본인을 다시 호출하는 것도 가능하다 이를 재귀호출이라고 부흔다.
def kkk():
    print('I am kkk function')
    kkk() # 이를 재귀호출 , 무한 반복과 흡사하다. while True: 무한반복과 다르게 일정 반복후에 멈춘다.

# kkk()RecursionError: maximum recursion depth exceeded

# while True:
#     kkk()  이 while문은 한번 반복하고 메모리 초기화 한 후 다시 초기화 다시이다. 
# 재귀호출은 한계가 있는 이유가 램에 무리한 영향이 갈까 봐 파이썬에서 금지, 계속열어서 램이 유지
# 함수가 계속 만들어져서 메모리 문제 발생
# 그래서 무한루프처럼 실랭되다가 결국 다운이 된다.
# 재귀 호출을 올바르게 사용하려면 함수의 호출이 멈추도록 종료가 가능하다, 형태로 구현해야 한다.

def ppp(n):
    if(n==0): return

    print('ppp function:',n)
    ppp(n-1)
    print('aaa')

ppp(5)
#--------------------------------


#8. 람다함수 lambda 코드가 간단한 함수의 정의를 단순하게 한줄로 축약하기
#8.1간단한 함수
def eee(a):
    return a*10
print( eee(2) )

#8.2 람다lambda 함수
fff = lambda a: a*10 #return 키워드 생략, 그리고 한줄, 함수이름대신 변수에 람다함수를 저장한다.

# 이 변수가 함수의 코드를 가지고 있기에
# 변수지만 함수의 이름처럼 호출 식별자로 사용할 수 있다.
print( fff(3) )

# 람다함수는 간단한 함수를 더 간결하게 표현하려는 문법
# 그냥 함수를 만들고 호출할떄는 굳이 사용할 필요가 없다.

# 람다함수는 어떤 함수의 파라미터로 함수를 전달해야 할 떄 사용된다.
# 고차함수= 함수를 파라미터로 받는 함수
# 함수도 값처럼 변수에 대입하는 것이 가능하다.
a = 10
b = a # a가 가진 값을 변수 b에 대입
print(b)

# 위 와 같이
def www():
    print('www function')

ooo = www # 함수명 뒤에 소괄호()를 쓰지 않았다.함수의 코드를 주었다.
print(ooo) #<function www at 메모리 위치>
#결국 ooo변수는 www함수명처럼 코드를 가지고 있다.
# 그렇기에
www()# 함수명 호출 함수가 가진 코드들이 실행이 된다.
ooo() # 변수명 호출한건데 원래 안돼야 하는데 변수가 코드를 가지고 있기에 실행이된다.

# 이런 특징을 활용해서 특정 기능의 코드들을 구현한다.
# 이를 활용한 표준함수 몇개 소개
aaaa = [1,2,3,4,5]
def cal_square(num):
    return num*num

# bbb = []
# bbb.append(cal_square(aaa[0]))
# bbb.append(cal_square(aaa[1]))
# bbb.append(cal_square(aaa[2]))
# bbb.append(cal_square(aaa[3]))
# bbb.append(cal_square(aaa[4]))
# 위 작업을 쉽게

# 리스트의 각 요소마다 특정한 함수가 연결되어 실행되도록 해주는 표준 가능 함수 map()
bbbb= map(cal_square,aaaa)
print(bbbb)# <map object at 0x0000020E9926B6C0> map이 되었다는 표시만 해준다.
print(list(bbbb))

# cal_square 함수의 코드가 매우 간결하니 별도의 def로 정의 안하고
# 바로 map()하면서 람다함수로 정의
cccc = map( lambda n:n*n, aaaa)
print(list(cccc))

#요소마다 적용될 함수의 코드를 조금 수정하는 것도 어렵지 않다.
# 제곱 --세제곱
dddd = map(lambda n:n**3,aaaa)
print(list(dddd))
#-----------------------------------------------
# doc string - 함수의 첫줄에 위피하며 함수의 기닝이 무엇인지 설명하는 용도 '''
# 이름을 전달받아 환영인사를 출력해주는 기능 함수 만즐기
def show_name(name):
    '''이 함수에 이름 전달==환영인사'''# 이를 doc string
    print(f'{name}님 환영합니다.')

show_name('andy')

# 수행내역
# chapter 5 파일 처리 전까지 p326 중요
# 유용한 예제가 많다.

#과제1
#1. chapter5 파일처리 전까지 ---- 유용함
#2. 마무리와 도전과제도 해보기
#3. Q6해보기










