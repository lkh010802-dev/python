# 주요 표준 내장 함수 (Built-in Functions)
# 표준 함수는 Python 프로그햄 작성시 가장 기본적이고 필수적인 기능을 제공한다.

# 가장 많이 사용되는 16개정도 소개

#1. print() : 데이터를 화면에 출력하는 기능

#2. input() : 사용자로부터 키보드 입력을 받을 수 있는 기능

#2. type() : 데이터(객체)의 자료형을 리턴해준다.

#4. len() : 문자열, 리스트 등의 길이나 요소의 개수를 리턴해주는 기능
message = 'Hello Pythion'
print(len(message))

aaa = [10,20,30]
print(len(aaa))
aaa.append(40)
print(len(aaa))

#5. sum() : 반복 가능한 객체의 모든 요소 합을 리턴해준다. list,tuple,dictonary
total = sum(aaa)
print(total)

#6. min(), max() : 반복가능한 데이터나 여러개의 인자(전달값)들 중 최소값, 최대값을 리턴해주는 기능
bbb = [43,54,65,75,68,35]
print(min(bbb))
print(max(bbb))

#7. abs() : 절대값을 리턴해주는 기능
num = 100
print(abs(num))
num = -100
print(abs(num))

#8. range() : 지정된 범위의 숫자 시퀀스(순서대로)를 생성해주는 기능
aa = range(5)
print(aa)           #range 라는 객체(범위값을 만들어준다)가 출력된다.
for a in aa:
    print(a)

#9. list() : 리스트를 새로 생성하거나, 다른 반복가능한iterable 객체(대량의 데이터)를 리스트형태로 변환해주는 기능
# 빈 리스트를 생성
my_list = list()
print(my_list)
# iterabie 객체를 히스트로 변환: 문자열, 튜플, 딕셔너리, 집합 등 리스트로 변환가능
aa = list('Hello')
print(aa)

bb = list((1,2,3))
print(bb)

cc = list({'a':10,'b':20})
print(cc)           #key만 list로 만들어서 준다.

dd = list({100,200,300})
print(dd)           #set은 순서대로 저장이 되지 않는다.

# 리스트의 연산자 +,*
ee = [10,20,30] + [40,50]
print(ee)
print(len(ee))

ee = [10]*5           #요소값을 반복적으로 추가해준다.
print(ee)

ee = [100,200,300]*5
print(ee)

ee = [1]*20 + [0]*7
print(ee)
#------------------------------------------------------

#10.map() : 반복가능한 객체의 각 요소에 특정 함수를 적용한 결과를 리턴해준다.
aaa = [10,20,30,40]
bbb = map(lambda n:n*10,aaa)
print(list(bbb)) 
# 곧바로 리스트로 결과를 주지 않고 map()객체가 만들어져 list()를 사용해야한다.

#11. filter(): map()처럼 각 요소마다 특정 함수(특정 조건을 결정하는)를 적용한 결과를 리턴해준다.
scores = [70,80,40,35,95,72]
#60점 이상만 뽑아내기
pass_scores = filter(lambda n:n>60, scores)
print(list(pass_scores))

#12. sorted(): 반복 가능한 객테의 정렬된 새 리스트를 리턴해주는 기능 - 원본은 정렬이 안된다.
aaa = [10,5,4,50,30]
bbb = sorted(aaa)           #원본안 aaa는 그대로이다.
print(aaa)
print(bbb)

#13. enumerate(): 반복 가능한 자료형(리스트,튜플,딕셔너리)에  인덱스 번호를 포함하는 튜플로 리턴해주는 기능
aaa= [10,20,30]
for v in aaa:
    print(v)
print()

for idx,v in enumerate(aaa):
    print(idx,v)

#14.zip(): 여러개의 반복 가능한 객체들을 병렬로 묶어 튜플의 반복자로 리턴해주는 기능
names = ['sam','robin','hong']
ages = [20,25,30]
people = zip(names,ages)
print(list(people))
#리스트로 만들거나 또는 반복문으로 묶여진 튜플들을 하나씩 사용 가능
for p in people:
    print(p)

#15. int(),float(),str(),bool(),dict(),set()등의 형변환 가능

#16. any(),all(): any()는 하나라도 참이면 True리턴, all()은 모두 참이어야 True
#요소들 중에서 특정 조건에 해당하는 것이 하나라도 있다면
scores=[4,8,7,6,3,7,9]
# 특정 점수를 달성하지 못한 값이 하나라도 있는가?
if any(n<5 for n in scores):
    print('5점을 달성하지 못한 점수가 존재')

if all(n<5 for n in scores):
    print('5점을 모두 미달')
else:
    print('일부는 5점 달성')
print()
#--------------------------------------------------------------------------

# 표준함수 중에서 데이터분석이나 ML 작업에서 많이 활용되는 [파일 입출력(처리)] 소개
# 프로그램이 종료되어도 보관하고 싶은 데이터가 있다면 Disk에 별도의 파일로 저장해야한다.
# 파이썬의 쵸준함수 중 차일 입출력(저장과 읽기) 기능을 아주 쉽게 함수로 제공한다.


#1) 파일에 문자열데이터를 저장(파일에 데이터 쓰는 행위)해보기
file = open("aaa.txt","w") #mode : 'w:write','r:read','a:append'
file.write('This is Python programming,하하하')
file.close()
#----------------------------------------

#2) 파일 데이터 읽어오기
file = open("aaa.txt","r")
# file = open("aaa.txt","r",encoding='UTF-8')
# 파일을 열 때 인코딩 방식을 지정할 수 있다.
# 데이터를 읽어오는 기능을 호출하면 읽어온 값을 리턴해준다.
contents = file.read()
print('읽어온 데이타:',contents)
file.close()
#-----------------------------------------
print()

#3) 파일 이어쓰기 모드 append mode
file = open('bbb.txt',"a")
file.write('aaa')
file.write('bbb')
file.write('ccc')
file.close()

#--------------------------------------------
# 줄바꿈을 하고 싶다면 데이터를 쓸때(write) 줄바꿈문자('\n)도 같이 써야한다.
file=open('ccc.txt',"a")
file.write('ap\n')
file.write('bn\n')
file.write('or\n')
file.close()

# 인코딩 방식에 대한 확인
# file = open('long story.txt',"a",encoding='UTF-16')
# contents = file.read()
# print(contents)
# file.close()

# encoding (default : 미국 표준협회에서 만든 표준안 , 한국어 windows os에서는 ANSI가 CP949로 지정이 된다. 영어권에서는 ANSI, 유럽은 Winsows -1982)
#1. UFT-8: 유니코드 문자 인코딩 방식 중 하나, 가장 널리 사용되는 인코딩
#2 UTF-16: 기본문자는 16비트 그 이상의 문자는 32비트로 인코딩 된다.
#3 EUC-KR: 한글 완성형 인코딩, 8비트 문자 인코딩
#4 CP949: EUC-KR의 확장 버전
#--------------------------------
# 사용자로부터 한줄 리뷰를 계속 입력받아 파일에 저장. 단 quit를 입력하면 종료
# append mode에서 대한 추가 실습

# file =open('ddd.txt',"a",encoding = 'UTF-8')
# while True:
#     message = input("리뷰입력:")
#     if message == 'quit' or message== '그만':
#         print('입력종료')
#         break

#     file.write(message+"\n")
# file.close()
# #---------------------------------------------

#4) 파일 저장 경로(위치) 지정해보기
file= open('Projects/files/aaa.txt',"w") # 쓰기모드는 파일이 없으면 생성한다. 하지만 폴더가 없으면 에러가 난다. 그래서 미리 폴더를 만들어 놓거나 파이썬코드로 폴더를 생성해야한다.(모듈필요)
file.write('good good')
file.close()

# 상위폴더를 위치 지정하는 상대경로 ../
file=open('../aaa.txt',"w")
file.write('have a good day')
file.close()

# 절대경로 지정해보기(권장을 안한다. 개발자 PC가 아니라 사용자PC기준이기 때문에 예측이 어렵다.)
# file=open('c:/Users/admin/aaa.txt',"W")
# file.write('tis is good')
# file.close()

#5) 여러줄의 문자열도 한번에 파일에 저장할 수 있다.
file = open('eee.txt',"w",encoding='UTF-8')
data='''
그만
하고 싳다
잔쩌로'''
file.write(data)
file.close()

#6) 리스트의 데이터들을 파일에 저장하는 것을 한번에 해주는 writelines()
names=['sam','robin','hong']
file=open('fff.txt','w')
file.writelines(names)# 여러개의 데이터를 줄바꿈하지 않는다. 
file.close()

# names=['sam\n','robin\n','hong\n']
# # 데이터가 많으면 \n 불가능 실무에서도 쓰지 않음
# # 배열의 각 요소마다 \n을 추가해주는 기능 함수를 만들어 연결한다. 연결 (mapping)해주기
# file=open('ggg.txt','w')
# file.writelines(names)# 여러개의 데이터를 줄바꿈하지 않는다. 
# file.close()


names=['sam','robin','hong']
file=open('ggg.txt','w')
names = map(lambda s:s+'\n',names)
file.writelines(names)# 여러개의 데이터를 줄바꿈하지 않는다. 
file.close()
#-----------------------------------------------------------------

#7) File 입출력 작업을 안전하게= 마치기 위해서 close()를 호출해야 하지만 실수로 누락할 여지가 있다. 이를 자동으로 처리해주는 with 키워드 영역
with open('hhh.txt','w') as file:
    file.write('good day')
# 영역을 벗어나면 자동으로 close()
# 또 다른 장점: 들여쓰기로 인해 파일작업에 관련된 코드들의 구별이 쉬워진다.
# 실무에서 선호하는 방식이며 거위 대부분 이 방식으로 코딩한다.

#8) 파일 데이터를 읽어올때도 당연히 with롸 함께 긴글을 읽을 때 너무 많이 읽어져서 파악이 용이하지 않을수 있다.'
# 보통 좀 긴글을 읽어들여 처리할 떄는 한번에 모두 일ㄷ지 않고 한 줄씩 읽어노는 방식을 선호한다.
with open('short story.txt','r',encoding='UTF-8') as file:
    # 한줄읽기
    # line= file.readline()
    # print('한줄 문자열:',line)

    # # 반복문으로 여러줄 읽기
    # for i in range(10):
    #     line= file.readline()
    #     print(i,":",line)

    # #3 한줄씩 리스트의 요소로 읽어오기
    # lines = file.readlines()# 리턴: 리스트
    # for i in range(len(lines)):
    #     line=file.readlines()
    #     print(i,':',line)

    #4 flie객체는 반복이 가능한 자료향(iretable)이기에 이 반복자를 이용하여 한줄씨 출력이 가능하다.
    for line in file:
        print(line)
#--------------------------------
print()
#--------------------------------

# 데이터 분석을 할려면 데이터셋 파일들을 읽어와야 하는데 이 파일들이 보통 엑셀현태처럼 표구조가 많다.
# 이 엑셀파일을 직접 읽어들이는 기능은 표준함수 open으로는 불가능하다, [셀구조를 이해할 수 없다]
# 만약 읽고 싶다면 엑셀에서 셀구조를 제외한 데이터만 뽑아서 일반 텍스트 파일로 만들어랴 하는데 이 기능은 엑셀프로그램에 있다.
# 각 셀 데이터를 구분하기 위해 콤마로 구분된 형식을 사용하는 .csv파일 형식의 데이터를 많이 사용된다.

# 9) csv 파일 데이터를 한줄씩 읽어오기
with open('member.csv','r',encoding= 'cp949') as file: # or UTF-8
    for line in file:
        print(line)
    # 일반적으로 한줄 데이터 'sam,20,seoul'd에서 원하는 카느이 값만 뽑아야 하는 경우가 많다.
    # 콤마, 로 구분된 한줄 데이터를 값별로 분하하기, 작업 수행(csv파일을 분석한다고 부른다. 영어로 parsing한다고 부른다)
        name, age, address,neno = line.split(',')
        print(name,age,address,neno)                  #neno은 그냥 공백이 들어가서 내가 임의로 수업과 달리 넣은 것
        # 주의할점. 파일에서 읽어들인 값을 그 생김새와 상관없이 무조건 문자열 데이터
        print(type(name),type(age),type(address))
        # 그래서 age값에 1을 더하고 싶다면 형변환해서 더해야 한다.
        
        # 데이터 셋의 첫줄의 칸이름(column명)이 써있다. '이름,나이,주소' 이건 데이터가 아니다. int변환하면 에러발생
        # int()로 바꿀 수 있는 모양새인지 확인한 후 변환시도
        if age.strip().isdigit():
            age_int = int(age)
            print(age_int+1)
print()
#------------------------------------------------
print()
#-----------------------------------------------
#실무에서 가장 많이 하는 행위중에 하나가 csv데이터셋에서 원하는 데이터를 추출하여 분석하는 것이다. 이를 대략적으로 경험해본 것이다.

# 10) mode에 추가된 것들 : +키워드가 붙어 있다. [write()와 read() 둘다 가능하다.]
with open('exanple.txt','w+') as file:# 파일이 없으면 생성
    file.write('new data...')
    # 파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

#2. 기존파일을 내용을 유지하면서 파일 끝에 새로운 데이터 추가
with open('exanple.txt','a+') as file:# 파일이 없으면 생성
    file.write('new data...')
    # 파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

#3. 기존 파일읽고 수정할 수 있다.커서의 위치가 처음(파일이 없으면 에러)
with open('exanple.txt','r+') as file:
    file.write('덮...')
    # 파일 커서를 첫번째 위치로
    file.seek(0)
    print(file.read())

# 과제 351p까지 읽어라 다 쓰니까 
# 예제가 유용하다. 특히 332p에서 소개된 예제를 직접 수행하면 좋다.
# 손코딩,마무리,도전과제 하세요

# 파이썬교과 마지막날까지 제출할 과제 풀기
#   















