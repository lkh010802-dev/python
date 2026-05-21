#모듈: 하나의 py파일에 모든 코드를 작성하면 기능별로 관리하거나 재사용하기가 어렵다.

# 모듈은 여러변수와 함수를 가지고 있는 코드 파일의 집합체

# 모듈의 종류

#1) 표준모듈 : 파이썬에 기본으로 내장되어 있어서 별도의 다운로드 설치 필요없이 import만 하면 사용가능[표준함수는 아님. 즉 import 해야만 한다.]
#2) 외부모듈: 파이썬 설치 할때 같이 설치된 pip(CLI패키지 인스틀러 프로그램 - package installer for Python)로 다운로드 설치 후 inmport하여 사용

# 먼저 표준모듈 중 활용이 많이 쓰는 모듈들
#1, math모듈 : 수학적 연산기능(함수)을 모아놓은 모듈 ~ ML에서 많이 활용
import math
print(math.sin(1))
print(math.cos(1))
print(math.log(100,10)) #로그값 
print(math.log(8,2)) # 로그는 앞에가 뒤에의 몇승인지
print(math.floor(3.7)) # 소수점 내리기
print(math.ceil(3.2)) # 소수점 올리기
# 반올림은 math모듈울 사용하지 않고 표준함수 round()이용
print(round(3.7))
print(round(3.2))

# 함수가 아닌 값을 가진 변수도 모듈안에 존재한다.
print(math.pi)
#-------------------------------------------------
print()

#1.1 모듈의 기능을 사용할떄 마다 math하는 모듈명을 쓰고 함수명을 쓰기에 번거롭다.
# 모듈명이 길면 더 번거로우니 import 하면서 module 명을 다르게 바꿔 부를 수 있다.
import math as m
print(m.pow(5,2)) # 제곱근

#1.2 모듈안에 있는 중에서 매우 자주 사용하는 기능이 있다면 모듈명을 쓰는 것 조차 번거롭다..
# import할 때 표준함수처럼 함수명만 쓰먄 되도록 모듈전체가 아닌 함수만 import할 수 있다.
from math import floor,ceil
print(floor(3.4))
print(ceil(3.4))
print()
#--------------------------------

#2.random 모듈: 랜덤값 제공 기능을 가진 모듈
import random
print(random.random()) # 0.0~~0.99..
print(random.randrange(10)) # randrange()함수를 쓰면 뒤에()안에 적힌 숫자(정수)를 랜덤하게 제공
print(random.randrange(5,16)) # 5~15까지 정수 중 랜덤

#list 요소 중 램덤히 값을 선택
aaa = [10,20,30,40,50]
print(random.choice(aaa)) #1개를 선택해서 입력
print(random.sample(aaa,3)) #3개를 선택 여러개를 선택하니 리스트로 준다.

#ex) 로또 번호 추첨
lotto = list(range(1,46))
print(lotto)
# 로또번호 45개 중 6개를 랜덤하게 선택
nums = random.sample(lotto,6)
print(nums)

# 낮은 번호 순으로 정렬
nums.sort()
print(nums)
print()
#===============================================================

#3) os모듈: 운영체제와 관련된 기능 모듈
import os
print('현재 작업폴더:',os.getcwd()) # current working directory
print('현재 폴더목록:', os.listdir()) # 현재폴더의 파일 및 폴더 목록

# 폴더 만들기
os.mkdir('dick') 
# 존재하는 폴더명을 다시 만들려고 하면 에러, 그래서 존재하지 않을때만 만들도록
if not os.path.isdir('dick'):
    os.mkdir('dick')

# 폴더 삭제하기
if os.path.isdir('dick'):
    os.rmdir('dick')

# v피일명 변경하기
if os.path.exists('aaa.txt'):
    os.rename('aaa.txt','nwe_name.txt')

# 폴더위치 이동
print('현재 폴더 위치:',os.getcwd())
os.chdir('..') # 상위 폴더로
print('현재 폴더 위치:',os.getcwd())
os.chdir('Python')
print('현재 폴더 위치:',os.getcwd())

#cmd 나 터미널 창에서 작성했던 대부분의 명령어를 파이썬 코드로 실행시킬수 있다.
os.system('dir') # 터미널에dir 명령러를 쓰는 것과 같은 기능
# 함수를 사용하는 취소선같은 것이 보인다면 더이상 사용을 권장하지 않는다는 뜻이다. deprecated되었다고 한다.
import subprocess
subprocess.run('dir',shell=True)
os.chdir('Projects')
subprocess.run('python ex01_print.py',shell=True)
print()
print('-'*39)
print()
#]-----------------------------------------------------
#4. datetime 모델 : 날짜와 시간 관련 기능 제공 모듈
import datetime
# 현재 날짜와 시간 얻어오기
now = datetime.datetime.now()
print(now)
print(now.year)
print(now.month)
print(now.day)
print(now.hour)
print(now.minute)
print(now.second)
print()

# 특정 시간 변경 기능
future = now.replace(year=(now.year+1))
print(future)
print()

# 경과시간 같은 것을 계산해야 하는 경우가 있다.
# 경과시간을 계산하기 편하게 시간의 기록을 카운팅한 값이 존재한다.
print(now.timestamp()) # 1970 -01 -01 0:0:0초부터 ms마다 카운팅 된 값
print()

#타임 스탬프로 기록한 숫자를 통해 특정 작업이 얼마나 시간이 소요되었는지 확인 가능하다.

start= datetime.datetime.now()
# 특정작업
for n in range(10000):
    print(n,end=' ')

end= datetime.datetime.now()
# 경과시간 계산 종료시간-시작시간
elipsed_time = end - start
print('경과시간',elipsed_time)

# 날짜 계산 프로그램 만들기 가능
a_day = datetime.datetime(2026,4,29)
today = datetime.datetime.now()
print('개강일로 부터 ',(today-a_day).days,'일 경과')
print()
print('-'*39)
print()

#5) time모듈
import time
# print('3초간 프로그램을 정지하갰습니다. 잠깐 기다려')
# time.sleep(3)
# print('프러그램 다시 시작')

# 타임스탬프로 더 간단하게 
print(time.time())
print(time.time_ns())
print()
#-------------------------------

#6) urllib 모듈: URL(Uniform Resource Locator)관련 기능 제공 모듈
from urllib import request
url = request.urlopen('https://www.naver.com/')
data=url.read()
print(data)