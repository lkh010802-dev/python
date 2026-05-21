# 데이타 분석을 통한 서비스를 개발 하려면 데이터 수집해야한다.
# 1.이 수집할 데이터는 크게'@1. 회사나 대인이 가진 매출데이터,회원,설문자료 등 엑셀파일같은  형태의 데이터일수도 있다.[파일 입출력 기능사용]
# 2. 날씨정보, 채용정보, 행사정보 등 웹을 통해 서비스 되는 데이터일 수도 있다.[urllib request,requests(외부모듈), Beautifulsoup(외부모듈)]


# 이렇게 애플리케이션 서비스를 개발할 때 사용할 데이터를 공개해주는 기술을 OPEN.API라고 부른다.
# 웹 데이터를 불러와서 분석하여 원하는 정보를 추출하는 직업이 서비스를 개발할 때 거의 필수기술

# 간단하게 웹 데이터를 읽어오는 실습을 위한 URL경로 이용
# 표준 모듈을 이용하여 웹 데이터 읽기 구현
from urllib import request

#1) 일반 텍스트파일 읽기
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/aaa.txt'
url=request.urlopen(address)
data = url.read()
print(data) # 한글이 깨져서 보인다.
print('-'*32)
# 한글을 해독하기 위해 UTF-8방식으로 해독 (디코딩- decoding)
print(data.decode('UTF-8'))
print()
print('-'*38)
print()
#------------------------------------

#실제 웹데이터들은 보통 표 형태안에 값들이 칸별로 구분되어 존재하는 경우가 많다 (회원정보,날자,매출데이터..)
# 엑셀형태의 파일이 너무 무거워서 값들만 추출하여 제공해준다.
#2. 대량의 데이터를 주는 파일을 읽기
address='https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/bbb.txt'
url=request.urlopen(address)
data=url.read()
print(data.decode('UTF-8'))
print()
print('-'*18)
print()
# 대량의 데이터에서 원하는 정보를 추출하려면
# 그래서 등장한 파일형식 CSV(콤마로 값들을 구분하는 방식,줄바꿈으로 아이템별 구별)
#3) .csv파일을 읽어서 원하는 정보를 추출하는 기능 구현
address= 'https://raw.githubusercontent.com/2017mrhi/python_network_files/refs/heads/main/ddd.csv'
url=request.urlopen(address)
data=url.read()
print(data.decode('UTF-8'))
print()

# 데이터를 수집한다는 것은 단순히 데이터를 전체를 가져오는 것으로 끝나지 않고
# 그 안에서 원하는 정보를 분리하여 추출할 수 있어야 한다.
# 이름, 나이, 전공, 주소를 각각 분리해야한다.

#1) 데이터를 줄 단위로 분리 레코드별 분리
data=data.decode('UTF-8')
lines=data.split('\n')
print('분리된 줄 수:',len(lines))

# 첫번째 줄은 제목글씨 줄이니 이것만 뽑아서 출력
print('-'*50)
labels = lines[0].split(',') # [name,age,major,address]
for label in labels:
    print(label,end='\t')
print()
print('-'*50)

# 나머지 학생들의 정보도 반복문으로 출력해보기
for idx in range(1,len(lines)):
    values=lines[idx].split(',')
    for v in values:
        print(v, end='\t')
    print()
print('-'*50)
print()

# 웹의 존재하는 대량의 데이터는 이런식으로 .csv나 .xml또는 .json과 닽은 파일형식으로 제공한다.
# 이 파일형식을 분석(parse)하여 원하는 정보만 뽑아서 분석하는 작업을 해야만한다.

#---------------------------------
# 책 읽어라
