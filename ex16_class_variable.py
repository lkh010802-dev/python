# 클래스 변수와 메소드, 객체를 생성하지 않아도 사용이 가능한 멤버[클래스명,멤버명]

# 클래스를 설계할 때 미리 만들어놓은 변수로서 객체로 만들지 않아도 클래스에 1개씩 존재하는 변수
# 보통은 같은 클래스의 객체들이 같은 값을 공유하는 목적으로 사용하는 변수를 클래스 변수로 만들어 사용한다.

# 신림고등학교 학생들의 명단관리 솔루션 서비스 개발
# 학생마다 다른 정보를 저장하는 Student 클래스를 선언 후 객체 생성
# 학생들의 학교명을 저장할건데 모두 같은 학교의 학생들이다, 그렇다면 궅이 객체마다 그 값을 가지고 있을 이유가 없다.
# 클래스 변수로 만들수 있음
class Student:
    # 아 클래스에 존재하는 클래스 변수
    school_name = '신림 고등학교'
    def __init__(self, name, grade):
        self.name = name            # 학생마다 다른 (인스턴스 변수)
        self.grade = grade          # 학년마다 다른
#---------------------------------

s1 = Student('지민',"1학년")
s2 = Student('윤호',"2학년")

# 각 개체마다 가지고 있는 값을 출력
print(s1.grade + ":" + s1.name + " - " + s1.school_name) # Student class에 선언된 클래스변수도 내것인양 사용이 가능하다.
print(s2.grade + ":" + s2.name + " - " + s2.school_name)
print()

# school_name이라는 클래스변수는 객체마다 존재하는 변수가 아니다.
#그렇기에 위처럼 s1.xxx라는 형태처럼 객체명으로 접근하는 것이 어색하다/
#그래서 클래스변수의 사용은 가급적 [클래스명,멤버명]으로 사용하는 것을 권장한다.
print(s1.grade + ":" + s1.name + " - " + Student.school_name)
print(s2.grade + ":" + s2.name + " - " + Student.school_name)
print()

# 클래스변수도 값 변경 가능
Student.school_name = '송파 고등학교'
print(s1.grade + ":" + s1.name + " - " + Student.school_name)
print(s2.grade + ":" + s2.name + " - " + Student.school_name)
print()

# 클래스 변수가 있으니 클래스 메소드도 존재한다.[클래스명,메소드명]
# 그렇기에 객체생성이 없어도 호출 가능함

class MyClass:
    # 일반 메소드 (객체를 생성했을때만 사용가능한 함수)
    def show(self):
        print('This is show method')
    
    # 클래스 메소드 (객체를 생성하지 않아도 호출할 수 있는 함수)
    # 이 메소드가 클래스 메소드라는 것을 파이썬에게 알려줘야 한다. 즉 표시해야한다.
    # 이때 사용하는 문법이 ['데코레이터'@]라고 부른다/
    # 이 데이레이터는 쉽게 이해하면 파이썬이 읽는 주석이라고 보면 된다.
    @classmethod
    def output(self):
        print('good')
# 일반 메소드는 객체를 생성하지 않으면 호출이 불가능다.
MyClass().show() # 객체생성 후 메소드 호출
# show() error 
# MyClass.show() error 객체 생성을 하지 않으면 일반 함수는 호출 X

# 객체 생성없이 클래스 메소드를 호출해보기
MyClass.output()
#-------------------

# p471읽고 공부
# 클래스 걸계 연습을 위해 공유 폴더에 'seoul_weather_2026.xlsx'파일의 한줄 데이터를 저장하는 클래스 설계 (변수 생성자 출력기능) 해보기
# 487p 클래스 변수메소드 손코딩
# p495까지는 안알려 준다, 알아서 하도록
