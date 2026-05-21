# class(클래스)와 objcect(갹채)

# class가 필요한 이유 소개, 서로 연관있는 변수끼리 묶어서 관리  (리스트와 딕셔너리와는 다르게 메소드를 가지고 있다. 쟈사용이 가능)
# 문법보다는 왜 이런 고민들이 필요했는지 이해하면서 학습하는 것이 중요하다.

# 예) 학생들의 성적을 관리한느 서비스(솔루션) 개발
# 학생의 (이름,국영수,평균) 데이터 저장
# 값을 저장해야하니 변수 필요 변수는 값 1개씩만 저장이 가능하다.

name = 'sam'
kr = 80
eng = 80
math = 90
avg = 80.0
print(name,kr,eng,math,avg)
print()

# 2번째 학생이 있다면? 이 값들도 저앙
# name ='robin' # 이렇게 기존 변수에 저장하면 촛 본째 학샹의 데이터가 없어진다.
name2 = 'robin'
kr2 = 50
eng2 = 40
math2 = 60
avg2 = (kr2+eng2+math2)/3
print(name2,kr2,eng2,math2,avg2)
print()

# 이런식으로 3,4,5.. 이런 식으로 변수들을 만드는 것은 번거롭다.
#2) 여러 데이터를 묶어서 관리하는 리스트, 튜플, 딕셔너리 사용하여 해결
# 리스트
aaa = ['sam',80,70,90,80.0]
bbb = ['robin',50,40,60,(50+40+60)/3]
print(aaa)
print(bbb)
print()

# 학생성적 분석을 위해 두 학생의 국어성적만 출력해보면?
print('학생1의 국어성적',aaa[1])
print("학생2의 국어성적",bbb[1])
print()
#국영수가 아니라 과목이 10개면 번거로워 진다.
# 즉 인젝스 번호를 이용해서 과목을 식별하는 것은 가동성이 떠어지고 기억도 안나서 불편하다.

# 3) 인덱스 번호 대신 식별자로 요소를 구별하는 딕셔너리를 활용하면 거 구별이 용이
aaa= {'name':'sam','kr':60,'eng':80,'math':90}
# 평균은 따로 계산
aaa['avg'] = (aaa['kr']+aaa['eng']+aaa['math'])/3
print('수학 성적:',aaa['math'])
print()

# 두번째 학생의 데이터 저장은 번거롭다.
# 딕셔너리는 가독성이 개선 된지만 매 학생마다 같은 구조임에도 같은 식별지를 계속 써야한다.
# 똑겉운 모양의 변수들을 dict처럼 묶어서 필요할땨 마다 묶음변수로 만들어주는 문법이 있다면'
#---------------------------------------------

# 똑같은 모양의 설계하고 그 설계대로 제품을 만들어서 사용하는 문법이 파이썬에서 제공된다.
#이름 class(묶음 설계도)와 obhect(객체 설계도대로 만들어진 제품) 라고 말한다.

# class: 연관있는 데이터(변수)와 기능(함수)을 묶어놓은 설계도'
# object: class설계도를 기반으로 실제 메모리에 안들어진 묶음
# 제품을 만들어야 기능을 사용하듯이 class를 객체로 만들어야 기능사용 가능
 
#4) 국엉수,평균 변수를 하나의 class로 묶는다는 설계,파리썬에게 이렇게 묶을 거라고 알려주는 설계도 만들기
#[1] 클래스 설계하기: 클래스의 이름은 그 묶음을 대표하는 명사형 영단어, 가급적이면 파스칼 표시법 
class Student:
    # 설계도를 객체 생성할 때 초기화를 위해 자동으로 실행되는 특별한 함수 존대 ++--__init__ (생성자), 함수 이름이 정햐져 있다.
    # 파이썬에서 class안에 작성하는 모든 함수는 무조건 첫번째 파라미터로 self를 지정해야한다.

    def __init__(self):
        print("객체생성 완료")
        # 멤버변수 만들기 -- 일반 변수와 가르게 class소속이다 라는 것을 표시해야 하는데 self)생성자의 파라미터변수)키워드 사용해야하고 class안에서 멤버변수를 사용할 때 무조건 서야한다.
        self.name = 'sam'
        self.kr = 80
        self.eng = 50
        self.math = 90
        self.avg = (self.kr+self.eng+self.math)/3
    # [5] 멤버변수를 출력해주는 기능(function함수) 설계
    def show(self):
        print('이름:',self.name)
        print('국어:',self.kr)
        print('영어:',self.eng)
        print('수학:',self.math)
        print('평균:',self.avg)
        print()
    # [6] 멤버변수의 값들을 파라미터로 받아서 대입해주는 기능 정의하기
    # self는 필수 파라미터
    def set_memvers(self, name, kr, eng, math):
        self.name = name
        self.kr = kr
        self.eng = eng
        self.math = math
        self.avg = round((kr + eng + math) / 3, 2)
#---------------------설계완료-----------------------

# 클래스를 만들었다고 그 안에 코드가 실행되지 않는다.
#[2] 학생 설계도를 기반으로 객체를 생성해보기 생성문법: 클래스명()
Student() # 위 설계도의 __int__()초기와 함수(생성자 함수)가 자동실행

# 같은 설계도로 필요할 또 객체를 생성가능
Student()

# 이 객체의 멤버변수들을 사용하기
print('위 Student 객체의 name 멤버 변수 사용,')
# syudent를 객체로 만들 때 이름을 주지 않으니 두 객체을 식별하여 부를 방법이 없다.
# 객테를 변수에 저장하고 이 변수명을 이용하여 객체를 제어하는 가법을 사용한다.
stu= Student()
# 이 객체를 저장한 stu 변수명을 ㅇ용하여 객체안에 있는 멤버변수들을 제어 가능하다.
print(stu.name)
print(stu) # dict와 다르게 값이 아니라 주소가 나온다.
# 객체는 사이즈가 너무 커서 stu변수안에 저장이 되지 않는다.
# 실제 객체는 Heap메모리영역에 만들어지고.
# 이 만들어진 위치(메모리주소(16진수c0000002323~~~))를 stu변수가 저장하고 있다,
# stu변수 이 주소값을 이용해서 실제 객체안에 있는 멤버변수에 접근하는 것
# 그래서 stu변수가 객체를 참조하여 제어하는 모습이어서
# 객체를 저장하는 번수는'참조변수 reference variable라고 부른다.

# 두번째 학생 필요, 변수를 일일이 만들 필요 없이 객체 1개만 생성하면 된다.
stu2 = Student()
print(stu2.name)
print(stu2)
# 이렇게 출력하니 모든 객체의 멤버변수값이 모두 같다.
# 그래서 두번째 학생의 멤버변수(데이터)를 변경
stu2.name = 'robin'
stu2.kr = 90
stu2.eng= 40
stu2.math = 70
stu2.avg = (stu2.kr + stu2.eng + stu2.math) / 3

# apaqjqustnrkqt ghkrdlsgoqhrl
print( stu2.name )
print( stu2. kr )
print( round(stu2.avg,2) )
print()

# 이렇게 stu.xxx()라는 형태로 코드가 작성되어 내가 접근하는 데이터가 어떤 학생의 값인지 쉽게 읽어진다.
# 3번째 학생('park,70,60,80)데이터 저장하고 출력

stu3 = Student()
stu3.name = 'park'
stu3.kr = 70
stu3.eng = 60
stu3.math = 80
stu3.avg = (stu3.kr + stu3.eng + stu3.math) / 3

print(stu3.name)
print(stu3.kr)
print(stu3.avg)
# d위처럼 멤버변수를 일일이 출력하는 것이 번거롭다.
# class를 설계할 때 변수말고 함수도 같이 선언한다면..
# stu3. 출력해() 이런 기능
#-----------------------

# 설계도면(class)에 멤버변수를 출력하는 기능 (function함수) 추가
#[5] 객체가 보유한 출력기능 사용하기
stu.show()
stu2.show()
# 참고로 객체 안에 있는 함수와 일반 함수를 구별하여 부르기 위해 객체안의 함수를'메소드.method'또는 멤버함수라고 부른다
#--------------------------

# [6] 4번째 학생을 만들어서 데이터를 저장하고 출력하기
stu4 = Student()
stu4.name = 'hong'
stu4.kr = 90
stu4.eng = 40
stu4.math = 60
stu4.show()
# 출력기능을 만들 수 있으니 저장할 값들을 란번에 각 변수에 저장해주는 기능도 만들 수 있더.
# Student 설계도면에 입력하기 추가

stu5 = Student()
stu5.set_memvers('kim',67,45,87)
stu5.show()
#---------------------------

# 언제나 객체생성후 값을 대입하는 기능 함수를 호출해야 한다 즉 2줄로 써야한다.
# 변수도 만들면서 값을 대입할 수 있었으니
# 객체로 생성하면서 값을 주면 되지 않을까>
# 개체생성할 때 클래스명() <-- 소괄호가 있는데 소괄호는 파라미터 전달이 가능하다/
# 객체를 생성할 때 자동으로 __init__ ()이 생성자 함수라는 것이니 파라미터를 줄수 있다.

# 그래서 초기화함수(생성자) 의 파라미터에 멤버변수의 초기값을 전달하는 형태의 실습
# [7] 회원정보[이름.나이,주소] 저장

# 클래스 설계 및 생성자함수에 값 전달까지
class Person:
    def __init__(self,name,age,address):
        self.name = name
        self.age = age
        self.address =address
        print('객체를 생성 했습니다.')
    
    def show(self):
        print('이름:',self.name)
        print('나이:',self.age)
        print('주소:',self.address)
        print()
#------------------------------------------------------
# 객체 생성
p1 = Person('kim',59,'seoul')
p1.show()

p2 = Person("lee",42,'busan')
p2.show()

#8) 리턴값이 있는 멤버함수(메소드)도 만들어 사용이 가능하다
# 파이썬, 웹, 인공지능 교과목 점수를 한버에 저장하는 크래스 걸계
class Stu:
    def __init__(self,name,python,web,ai):
        self.name =name
        self.python = python
        self.web = web
        self.ai = ai

    def show(self):
        print(self.name,self.python,self.web,self.ai)
        print()

    # 총점을 계산하여 리턴해주는 기능
    def get_total(self):
        return self.python +self.web +self.ai
#---------------------------------

# 객체생성
s1 = Stu('hong',69,59,70)
s1.show()
s2 = Stu('lee',90,80,99)
s2.show()


total1 = s1.get_total
total2 = s2.get_total
print(total1)
print(total2)

s3 = Stu() #값을 나중에 키보드로 입력받고 싶다면 생성할 때 값을 안주어야 하는 경우가 생긴다.
# 그냥 쓰면 에러 만약 기본값으로 포기화를 하고 싶다면
#