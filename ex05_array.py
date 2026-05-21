# 대량의 데이터를 다루는 배열의 필요성 확인한다.

# 학생의 3명 성적 데이터 다루기

student1 = 70
student2 = 80
student3 = 60

# 출력하려면 각각의 변수명 별로 출력해야 한다.

print(student1)
print(student2)
print(student3)

# 만약 이런 학생이 20명, 40명, 100명이면 변수가 그만큼 늘어나고 출력도 늘어난다.
# 이 변수를 한번에 묶어서 저장하면 더 편하지 않을까 생각한다.

students = [70,80,60]
print(students)
# 값들을 알아서 출력하낟,
# 값을 하나씩 뽑아서 사용도 가능하다,
print(students[0])
# 반복문으로 여러개의 요소값 출력 가능하다.
for m in students:
    print(m)
print()

#------------------------------------------

# 대부분의 프로그래밍 언어들은 대량의 데이터를 다루는 문법을 배열 Array라고 부른다.
# 파이썬은 Array를 사용 안하나 대신 list,tuple,dixtionary가 존재한다.

# List [] = 값의 변경 및 요소의 추가,삭제가 가능하다.
aaa = [10,20,30,40] # 용어: 요소 element, 인덱스 index
print(aaa) #리스트의 요소 값들을 [] 표시하여 출력해준다,.
print(type(aaa)) # class = list
# 요소값 사용 - 인덱스 번호 사용
print( aaa[0] )
print( aaa[1] )
# print( aaa[4] ) 에러가 난다. 리스트에 인덱스가 범위를 벗어나기 때문이다.

# 요소의 개수가 많으면 일일이 출력하기 불편하다.
# 반복문을 이용하면 같은 모양의 출력을 쉽게 처리할 수 있다.
for n in range(4): #0,1,2,3,4
    print(aaa[n])
print()
# for문은 기본적으로 여러개의 데이터에서 요소를 뽑아오는 문법
for e in aaa:
    print(e)
print()

# 각 요소들에 1 출력된 값을 출력해보기

for e in aaa:
    print(e+1)
print()

#각 요소들의 총함 구하기
total = 0
for n in aaa:
    total += n
print(total)
print()
# 요소값 변경 요소1개를 일반변수처럼
aaa[0] = 100
print(aaa)

# 요소추가기능 = append(),insert()

aaa.append(50) # 리스트 기차의 가장 마지막에 요소 하나가 새로 추가된다.
print(aaa)

aaa.insert(0, 1000) # 0번방 위치에 1000을 새로 삽입한다. 기존 요소들은 옆으로 밀린다.
print(aaa)

# 요소 삭제 remove(), del, clear()
aaa.remove(100) #100이라는 값을 가진 요소를 제거한다.
print(aaa)

del aaa[2] # 2번방 요소를 제거
print(aaa)

aaa.clear() # 모든 요소 삭제
print(aaa)

# 요소의 개수를 알려주는 가눙함수 len()
print(len(aaa),'개')

# 요소들의 자료형은 서로 달라도 된다.
aaa= [10,1.3,False,'se']
property(aaa)

for e in aaa:
    print(e)
print()
#-----------------------------------------------------

# 리스트의 여러가지 유용한 기능[function함수들]
#1) 요소의 순서를 뒤집기 - 원본이 변경된다.
aaa.reverse()
print(aaa)

#2) 요소 정렬
aaa=[4,7,5,3,36,56]
aaa.sort()
print(aaa)

#3) 요소 중 특정 값의 인덱스 번호 위치 얻어오기
print(aaa.index(7))

#4) in 연산자로 특정 요소가 있는지 여부를 알 수 있다. T,F
print( 7 in aaa )
print( 888 in aaa)
print(777 not in aaa)

#5) 특정값이 리스트안에 몇개 있는지 카운팅한다.
print(aaa.count(4), "개")

#6) 특정값을 꺼내오기, 인덱싱연산자를 이용한 사용과 다르다.
# 인덱싱을 썼다고 없어지는게 아니다.

n = aaa.pop(3) # 3번방 요소가 꺼내진다, 리스트에서 벗어나진다.
print(n)
print(aaa)

#7) e다른 리스트를 내 리스트 뒤에 한방에 추가하는 기능이다.
aaa= [10,20,30]
bbb= [4,5,6]
aaa.extend(bbb)
print(aaa)

# . extend()는 라스트의 확장이다.  사용이 빈번하다. 하지만 함수기능 자체는 많이 상용되지 않는다.
# 리스트도 +라는 결합 연산자가 적용
ccc=[123,234,356]
print(aaa+ccc)
print()
#-------------------------------------------------------

# 2차원 리스트, 리스트 안에 또다른 리스트가 있는 것
aaa = [[10, 20, 30, 40], ['a', 'b'], [3.2, 1.2, 3.5]]
print(aaa)
print(aaa[0][0])
print()

#len()의 사이즈를 확인할 때 주의해야 한다.
print(len(aaa))
print(len(aaa[0]))
print(len(aaa[1][0]))

# 중첩 반복문으로 모든 좌석의 값들 출력해보기
for row in aaa:
    for e in row:
        print(e,end='\t')
    print()
print()
#-------------------------------------------------------

# 리스트를 사용하여 여러 데이터를 다루는 예제 2개 소개
#ex1) 학생 성적들의 총합과 평균
socres = [68,97,87,67,56,58]
total = 0
for socre in socres:
    total += socre

print('총',total)
print('평',total/len(socres))
print()

#ex2) 일주일이 온도 중에서 가장 더운 날의 온도와 요일
week_temperatur = [14,12,25,15,20,19,17] # 월~일 온도
# max_temperatur = max(week_temperatur)
# print(max_temperatur)
hi = week_temperatur[0]
for temp in week_temperatur:
    if temp>hi:
        hi = temp

print('최고',hi)
idx = week_temperatur.index(hi)
print(idx)

if idx == 0:
    print('월')
elif idx == 1:
    print('화')
elif idx == 2:
    print('ㅅ')
elif idx == 3:
    print('ㅁ')
elif idx == 4:
    print('ㄱ')
elif idx == 5:
    print('ㅌ')
elif idx == 6:
    print('ㅣ')
print()

week = ['ㅇ','ㅎ','ㅅ','ㅁ','ㄱ','ㅌ','ㅇㅇㅇ']
print(week[idx])
print ()
#-----------------------------------------------

# Tuple () = 요소의 값 변경 및 추가,삭제 불가.
bbb=(10,20,30)
print(bbb)
print(type(bbb))

# 튜플의 요소값 출력은 리스트와 동일
print(bbb[0])
print(bbb[2])

# 값 변경과 요소 추가, 삭제가 불가능하다.
# bbb[0] = 100 TypeError: 'tuple' object does not support item assignment
#.append()도 지원 안한다.

# 특이란 튜플 생성 문법
bbb= 100,200,3000 # 자동으로 () 묶어준다:오토박싱 기술
print(bbb)

# 반대로 튜플의 요소값들을 분해해서 여러 변수에 한번에 대입 가능하다.
a,b,c = 100,200,300 # a,b,는 기본 정수다 not tuple
print(a,b,c)
print()
print('-'*30)
print()
# 반복문으로 요소점근 가능
for e in bbb:
    print(e)
print()

# 튜플은 원본데이터를 실수로라도 건드리지 못하도록 할 때, 유용하다.
#---------------------------------------------------------------


# Dictionary {} = key:balue 쌍으로 요소를 저장한다.(변경 및 추가,삭제 가능)

ccc= {'name':'sam','age':20,'addres':'buchon'}
print(ccc)
print(type(ccc)) #class dict

# 요소값 접근은 인덱스번호 대신에 식별자 key사용
print(ccc['name']) 

# 리스트처럼 요소의 값 변경 추가 가능
ccc['age'] = 25
print(ccc['age'])

ccc['email'] = 'ddd@dddd'
print(ccc)

del ccc['email']
print(ccc)

# ccc.clear()
# print(ccc)

# in 연산자, 특정 식별자 key를 가지고 있는지 확인 가능하다.
if 'name' in ccc:
    print(ccc['name'])

# 존재하지 않는ㄴ 키로 점근하면 에러

# 키로 접근할 때 엘가 적정이 된다면 위처럼 if문을 쓰거나, 
# 안전하게 값을 얻어오는 기능함수를 사용한다.
value = ccc.get('tel') # 없는 키를 사용하면 None값을 준다.
print(value)
value = ccc.get('name')
print(value)

# 딕셔너리 요소를 반복문으로 쓰기엔 번거롭다.
# 1) 딕셔너리에 for in 반복을 처리하면, 값이 오지 않고 키 값들이 반복된다.
for key in ccc:
    print(key) # 주소의 이름을 가져오지 그 안에 들어있는걸 가지고 오지 않는다.
print()

# 반복되는 키값을 이용하여 값을 접근한다.
for key in ccc:
    print(key,":",ccc[key])

#2) key와 요소값을 한번에(튜플사용) 얻어와서 반복
items = ccc.items()
print(items)
for items in items:
    print(items[0],'-',items[1])
print()

# 위 item은 튜플아가애 일반변수로 분해해서 변수로 넣을 수 있다.
# for key,value in items:
#     print(key,"~",value)
# print()

ddd= [[10,20,30],(4,5,6),{'id':'aaaa','ps':'1234'}]
print(ddd)
print(ddd[0])
print(ddd[0][2])

print(ddd[2]['ps'])
print()

# ex) 리스트를 만드는 특별한 문법[리스트 내포 list comprehensions]
# 반복문으로 리스트의 요소를 만들어야 할 때 간결하게 한줄로 쓰는 문법 - 데이터 분석에 많이 사용
#1) 기존 방식대로 반복문 리스트 생성
aaaa= []
for n in range(1,10):
    aaaa.append(n)
print(aaaa)

#2) 리스트 내포 문법으로 간략화
bbbb = [n for n in range(1,10)]
print(bbbb)

# 위 리스트 내포 표현식을 다소 응용하면 2~10까지 짝수 제곱 구하기
cccc= [ n**2 for n in range(2, 11 ,2)]
print(cccc)

# 리스트 컴프리헨션 기능은 요소값을 필터기능도 구현 가능하다.
# 원래 리스트에서 특정 조건의 요소만 뽑아서 새로운 리스트 생성[테이터분석에 매우 많이 쓴다]
scores = [78,68,58,97,86,98,96]

pass_scores = [ score for score in scores if score>=60]
print(pass_scores)

# 사용자 입력 숫자만큼 리스트의 요소를 만들기 , 단 리스트의 초기 숫자값은 0
# n = int(input("개수를 입력하세요:" ))
# eee = [0 for n in range(n)]
# print(eee)
print()

# 컴프리헨션 문법이 번잡해서 별도의 조건없이 간단하게 순서대로 있는 값들로 만든다.
ggg = list(range(5))
print(ggg)

hhh = list(range(2,11,2))
print(hhh)
print()
#--------------------------------------------

# 리스트로 데이터를 다루면 좋은 점, 대량의 데이터를 다루는 파이썬언어에 내장된 함수,기능의 사용이 가능해진다.
# 리스트,튜플,딕셔너리등과 관련된 파이썬의 내장 함수들
#1) 리시트의 요소들 중에 최소,최대,총합을 구해주는 파이썬 내장함수
numbers = [12,34,345,7656,2,345,56]
print(max(numbers))
print(min(numbers))
print(sum(numbers))
print()

# min,max는 리스트가 아니여도 적용가능
# sum제외

#2) 요소들의 순ㄴ서를 반대로 뒤집기 [ reversed() 원본 불변]
aaaa = reversed(numbers)
print(aaaa)# 뒤집어진 객체이지만 아직 리스트로 선언이 안되었다.
print(list(aaaa))# list 선언
print(numbers)

#3) 리스트를 반복문으로 접근할 때
m = ['s','se','ge']
for idx,value in enumerate(m): # enumerate:나열하기
    print(idx,":",value)
print()

#---------------------------------
#p515
#4) set: 집합 {}--서로 다른 데이터를 묶어서 관리하는 문법
# 중복된 데이터의 저장을 허용하지 않는다. 중복데이터는 무시
# 딕셔너리처럼{}중괄호를 사용하지만 키식별자를 샤용하지 않고 값만 나열한다.
ddd = {'sma','robin','park','sma','hoing'} # 중복된 'sam
print(ddd) # 순서대로 저장되어 있지 않다.
print(type(ddd))
# 순서가 없어서 인덱스 번호라는 개념이 없다.
# print(ddd[0]) error

#for in 문법을 사용하면, 요소별로 접근이 가능하다.
for e in ddd:
    print(e)
print()

# 리스트레서 중복된 요소를 제거할 때 사용가능하다
aaa = [10,20,30,40,10,20,30,20,20,10,3400]
bbb = {e for e in aaa} # set값들이 나열된다. 자연스럽게 중복이 제거
print(bbb)
print()

# '집합',의 주요연산자가 제공된다.
#교,합,차 등등의 집합.
# 합집합은 |또는 .union()
aaa = {1,2,3,4,5}
bbb = {3,4,5,6,7}
print(aaa.union(bbb)) # 합집합 연산
# 교집합은 &또는 .intersection()
# 차집합은 -또는 .difference()

# chapter4에 list와 dictionary 가 소개 p271
#마무리, 도전과제 손코딩 후 과제풀이
# 학습 없으면 걍 알아봐라
# p316도 봐라


