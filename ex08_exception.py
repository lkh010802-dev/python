# 예외 처리 exception

# 문제가 있는 상황을 말하는 용어 2개
#1. Error(오류) : 문법적으로 문제가 있어서 실핼조차 불가능한 문제
#2. Exception(예외) : 실행 중(run time) 문제가 발생

# Exception 의 대표적인 예
#1) 개발자가 작성한 오직이나 계산을 잘못한 경우: 배열(list)의 인데스 번호 오류
#2) 네트워크나 하드 디스크의 파일제어 오류

# 예외처리는 예외가 발생하지 않도록 하는 것이 아니라 예외가 발생하더라도 다운되지 않고 다음 코드들이 이어서 실행되도록 하는 문법

print('예외 처리에 대해 알아보기--------')
print()

#1) error상황
# 10 == a # 문법에러 == 실행조차 안된다 위 안내문구도 출력이 안되어 문법을 고쳐야한다.

#2) 예외 상황
# print(10/0) # 0나눗셈은 불가능 즉 문법적 에러는 아니지만 수행이 불가능 한 정도
# 에러처럼 코드가 멈추지만 이 코드 전에있는 모든 코드들은 정상 실행이 된다.
# exception이 발생하면 그 코드 이후부터는 실행이 안된다.
# 예외가 밯생하면 그 줄 아래가 모두 실행되지 않으니 프로그햄 전제가 여기서 멈춘다. 즉 앱이 다운된다.
# 여기서 예외가 발생하면 그 아래 모든 줄이 실행더ㅣ지 못하는 문제를 해결하는 것을 예외처리라고 부른다.

#--------------------------------------------------------
# 예외처리하는 모습을 실습해보기 위해 대표적인 4가지 상황 처리해보기
#1) 0나눗셈
n=0
try:
    print(10/n)
except:
    print('0으로 나눌 수 없다.')

#2) 리스트의 인덱스 번호를 잘못 사용하는 경우
aaa=[10,20,30]
try:
    print(aaa[3])
except:
    print('잘못된 인덱스 번호를 사용했습니다.')

#3) 다른 자료형과 연산[문자열+숫자]
try:
    print('aaa'+3)
except:
    print('문자 숫자 더하기 안됨')

#4) 바꿀 수 없는 자료형을 형변환을 시도
try:
    print(int('1jj'))
except:
    print('1jj 데이터는 정수로 변환될 수 없어요')

print()
print('-'*38)
print()

#오류 가능성이 있는 코드는 try애, 성공했을 때만 실행하는 코드를 별도의 영역에 구분하여 작성한다,
#ex) 정수를 입력받아 제곱하는 작업
# #try블럭만으로 처라허는 코드
# try:
#     number = int(input('숫자 입력: '))          #에러가 날 수 있는 상황의 코드
#     print('압력한 정수의 제곱',number**2)       # 성공 했을 때 코드
# except:
#     print('정수만 입력')


# #성공했을 때 처리하는 코드를 분리하는 else영역을 사용하는 코드
# try:
#     number = int(input('정수입력'))
# except:
#     print('정수만 입력')
# else:
#     print('입력한 정수의 제곱',number**2)
# 위 내영은 기능적인 부분보다는 실습적인 경향이 크다.



# 예외 상횡괴 상관없이 무조건 수랭할 작업이 있다면 finallly 마침내 하는 영역에 작성
try:
    file= open('aaa.txt',"r")
    print(file.read()) #스트림을 통해 데이터를 읽어오기( 에외 만들기 )
    #print(file.reah())
    # file.close()
except:
    print('예외가 발생했습니다.')
finally:
    #예외가 발생하든 란하든 무조건 실행
    print('파일 스트림 닫힘')
    file.close

#------------------------------------------------
print()
#예외 상황이 발생했을 때 그 정보를 안ㄹ고 싶다면>? 예외 정보를 가진 Exception이라는 객체(변수,함수)를 이용한다.

try:
    print(10/0)
except Exception as e:
    print('예외발생')
    print('예외종류',type(e))# <class 'ZeroDivisionError'>
    print('예외의 이유',e)
print()

try:
    nnn=[10,20,30]
    print(nnn[5])
except Exception as e:
    print('예외발생')
    print('예외종류',type(e))# 
    print('예외의 이유',e)
print()

# try:
#     number = int(input('d:'))
# except Exception as e:
#     print('예외발생')
#     print('예외종류',type(e))# 
#     print('예외의 이유',e)
# print()

#try 영역안에 예외가 여러개 발생될 여지가 있다면 어떤 예외인지 대응하기 어렵다.
# 이 때 Exception의 종류를 이용하여 구분하여 대응
# # ex) 사용자로부터 정수 2개를 입력받아 나눗셈하는 프로그램
# try:
#     num1 = int(input('num1: '))
#     num2 = int(input('num2: '))

#     div = num1/num2
#     print('나눗셈: ',div)
# except ValueError as e:
#     print('입력은 정수만 가능')
# except ZeroDivisionError as e:
#     print('0나눗셈 안됨')
# except Exception as e:
#     print('알수 없는 예외가 발생')

#-----------------------------------------------
# 강제로 예외를 던지는 문법 키워드 raise다른 언어들에서는 throw라고 부른다.
#ex) 원래 파이썬은 음수를 입력헤도 에러는 아니다. 이 프로그램에서는 양수만 원한다 즉 음수를 입력하먄 예외라고 하고 싶을 때
#1) if-else문 사용
# num = int(input('num: '))
# if(num<0):
#     raise Exception# 강제로 예외로 할꺼디.
# else:
#     print('num: ',num)
# print()

# 예외처리 해보기
try:
    num = int(input('num: '))
    if(num<0):
        raise Exception# 강제로 예외로 할꺼디.
    else:
        print('num: ',num)
    print()
except:
    print('양수만 입력')

print()
print('-'*29)
print('코드 종료')

# 수행내용 알아서 chapter 6장 완료

