#[별외] 파이썬에서 사용하는_(언더스코어)의 다양한 의미

#0 스네이크 표기법의 단어 연결
project_title= '중간에 띄어쓰기 역할'

#1. 파이썬의 인터렉티브 쉘 에서 _는 이전 쉘의 리터럴 값 출력을 다시 요청.

#2. for문을 사용할 때 value변수를 특별히 사용하지 않을 때
for i in range(3):
    print("Hello")
print()

for _ in range(3):
    print("Hello")
print()

#3. 리스트, 튜플의 요소를 분해하여 변수들애 대입해야 할 때 중간에 필요없는 값이 있을 때
aaa=('sma',20,'seoul')
print(aaa[0],aaa[2])
name,_, address =aaa
print(name,address)
print()

#4. 숫자 데이터를 표기할 때 자리수 구분을 용이하게
print(1000000) # 일기 힘들다.
print(1_000_000) 

#5. 언더바의 위치와 개수에 따른 네이밍 관습(컨벤션)
# 뒤에 하나의 언더바 max_:파이썬에 이미 예약된 키워드, 표준함수ㅡ 모듈과 같은 이름의 변수명 사용에 대한 문제를 사용할 때 사용한다.
max_=max(10,20,30)
print(max_)
for_ = [n for n in range(3)]
print(for_)
print()

# 앞에 하나의 언더바 _max: 모듈이나 클래스 내부애서만 사용하는 변수/함수 모듈 추가할 때 import*할떄 제외
from modules.mymodule import *
print(title)
# print(_message) # _는 모두에서 제외

# 앞뒤에 두개의 언더바 __init__: 내장변수, 매직메소드, dunder(double under)메소드 파이썬에서 정해놓은 특정한 식별자들
print(__name__) # "__main__"

class Person:
    def __init__(self):
        print('초기화함수(생성자')
Person()

#앞에만 2개 언더바 클래스의 멤버를 외부에서 .연산자로 접근 불가능하게 private변수
class Member:
    def __init__(self):
        self.name = 'sam'
        self.age = 20
        self.__address = 'se'
    def show(self):
        print(self.name,self.age,self.__address)

m = Member()
print(m.name)
print(m.age)
# print(m.__address)

m.show()
# 멤버변수를 실수로 잘못 건드릴까 봐 건너뛰는 역할