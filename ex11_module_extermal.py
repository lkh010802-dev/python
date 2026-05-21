# 외부 모듈 - 개발자나 업체에서 특정 기능들을 미리 작성하여 제공한 라이브러리
# 파이썬 개발 환경을 구축할 때 자동으로 설치되지 않기에
# 사용하려면 사전에 다운로드 및 설치작업이 필요

# 이런 외부모듈은 pypi라는 파이썬 중앙저장소 서버에 등록되어 제공
# 이 서버에서 모듈을 본인 pc로 다운로드 및 설치를 쉽게 해주는 cli프로그램이 있다.
# 이 모듈 설치 프로그램이 pip(package installer for python라고 부른다. 
# pip는 파이썬 개발 환경을 구축할 때 이미 함께 설치되어 있다.

# pip를 이용하여 외부모듈울 설치하고 사용하는 맛보기 실습
# 자세히는 안하나 웹사이트의 지식이 없는경우 자세한 공부가 불가능하다.
# 외부모듈중 많이 사용하는 모듈: matplorlib, pandas, numpy, seleniym, Beautifulsoup, requests

#1) requesets -- 서버데이터를 읽고 쓰는 작업 기능 모듈[urlib보다 고수준 모듈, 예외처리, 디코딩, 쿠키, ,세션, 파일 업로드, json형식처리 등을 자동으로 편하게 수행해 준다.]
# 1/ requests 모듈 다운로드 및 설치
# -- pip 는 cli프로그램 터미널 또는 cmd창에서 명령러호 설치하는 프로그램
# 터미널을 실행하고 이해 명령어를 쓰면 다운로드 및 설치가 된다.
# pip install 모듈 

# pip install requests

#/2 모듈사용
import requests
import json
#3/ 서버에 있는 텍스트 문서 읽어오기
response = requests.get('https://raw.githubusercontent.com/kitesoft2058/python-request-test/refs/heads/main/aaa.txt')
# response 는 글씨 데이터가 아니라 응답된 데이터와 상태값을 가진 객체이다.
print(response.status_code) # 서버의 응답결과에 대한 상태값  [200 = ok , 404 = not found, 403 = 권한없음]
print(response.text) # 응답된 글씨 데이터 한글 인코딩이 자동으로 된다.
print()

# #4/ 대량의 데이터를 구분하기 용이 하도록 데이터를 작성하는 파일형식 3가지(csv, xml, json) 중 가장 선호하는 json파일 형식을 쉽게 분석해준다.
# response2 = requests.get('https://raw.githubusercontent.com/kitesoft2058/python-request-test/refs/heads/main/bbb.txt')
# print(response2.status_code)
# print(response2.text)
# print()
# # 원하는 데이터를 추출해야 한다. 이를 parse라고 부른다.
# #응답된 json덷이터를 python의 Dictionary로 변환 해주면 식별자 key 로 값을 쉽게 취들이 가능하다.
# print(type(response2.text))
# data_dict = response2.json()
# print(type(data_dict))

# # dictionary 타입이기에 식별자로 원하는 값을 가져올 수 있다
# print(data_dict['data_title'])
# print(data_dict['total_count'])
# print("-"*30)
# print()

# import requests

# response2 = requests.get(
#     'https://raw.githubusercontent.com/kitesoft2058/python-request-test/refs/heads/main/bbb.txt'
# )

# print(response2.status_code)
# print(response2.text)
# print()

# print(type(response2.text))

# # JSON → dict 변환
# data_dict = response2.json()

# print(type(data_dict))

# # dict 데이터 접근
# print(data_dict['data_title'])
# print(data_dict['total_count'])



#------------------------------------
# #3) 인터넷에 공개된 이미지의 URL만 주면 다운로드 하는 프로그램
# address = 'https://cdn.pixabay.com/photo/2019/07/18/01/05/lotus-4345296_1280.jpg'
# response3 = requests.get(address)
# print(response3.status_code)
# # print(response3.text) # 2진수 픽셀데이터가을 글씨로 읽으려니 꺠진다.
# # print(response3.content) # 2진수 데이터를 읽어온다 2진수는 값이 너무 길게 표시되기에 터미널에는 16진수로 표현된다.
# print()

# # 위 바이너리로 된 이미지 데이터를 파일저잘기능을 이용해서 파일로 저장한다.
# file = open('Progects/download/aaa.jpg','wb')
# file.write(response3.content) # 바이너리 데이터를 파일에 쓰면 이게 이미지파일 저장
# file.closed()
# print('파일 다운로드 성공')
# #-----------------------
import requests

# 인터넷 이미지 주소
address = 'https://cdn.pixabay.com/photo/2019/07/18/01/05/lotus-4345296_1280.jpg'

response3 = requests.get(address)

print(response3.status_code)
print()

# 바이너리 저장
file = open('Projects/download/aaa.jpg', 'wb')

file.write(response3.content)

file.close()

print('파일 다운로드 성공')

# 다운로드 받은 이미지 데이터를 'aaa.jpg'라는 같은 이름으로 저장하면 덮어쓰기
# 그래서 보통 다운로드 할 때 겹치지 않는 이름을 사용
# 방법1) 날짜를 이용하는 방법 "img_20260514323.jpg" 2026~~~ 시간을 저장
# 방법2) 원본파일명(1), 원본파일명(2)로 저장
import requests
import datetime
import os

# address = input('다운로드 하고 싶은 이미지 URL 입력: ')

# response4 = requests.get(address)

# # 날짜를 이용하여 중복되지 않는 파일명 만들기
# now_data = str(datetime.datetime.now())

# # windows 파일명 특수문자 제거
# now_data = now_data.replace(',', '')
# now_data = now_data.replace(':', '')
# now_data = now_data.replace('.', '')
# now_data = now_data.replace(' ', '')
# now_data = now_data.replace('-', '')

# # 저장 폴더 생성
# os.makedirs('Projects/download', exist_ok=True)

# # 파일명 생성
# file_name = 'Projects/download/' + now_data + ".png"

# print(file_name)

# # 파일 저장
# file = open(file_name, 'wb')
# file.write(response4.content)
# file.close()

# print("저장 완료")

# open api처럼 데이터를 제공해주는 경우도 있지만
# 필요한 데이터가 open api로 제공되지 않는 경우더 있다.
# 보통 이럴때는 웹 페이지의 내용을 그래도 읽어와서 그 안에서 데이터를 추출
# 이를 웹 스크래핑 or 웹 크롤링이라고 부른다 ,, 2부에서 계속

# 이번 시간에는 웹 페이지 (문서) 데이터를 읽어오는 맛보기
# 웹 페이지(문서)는 htmL이라는 언어로 만들어져 있다.

# 웹 수업시간에 정식으로 소개 예정이며
# HTML를 작성해보면서 웹 페이지를 만드는 모습 경험 그 안에서 정보까지 추출

# 웹페이지 만드는 연습 - [wed=test]폴더를 만들어. html 문서를 작성해보기 (.html.css.js)

# HTML에서 원하는 정보 추출 실습
# 예제1) 간단한 HTML 페이지 분석
response5 = requests.get('https://mbca2025aix.dothome.co.kr')
print(response5.text)
print()

# 읽어온 HTML 태그를 구별하여 원하는 정보를 추출하는 행위를 parse
# HTML 태그를 쉽게 해독해주는 외부모듈 사용 Beautifulsoup

# bs 모듈도 외부모듈이기에 다운로드 및 설치( pip install beautifulsoup4)
# BS모듈 사용
from bs4 import BeautifulSoup

#  HTML을 파싱하기 위해 위 응답된 HTML 데이터를 Beautifulsoup객체에게 연결해주기
soup = BeautifulSoup(response5.text, 'html.parser')

# soup을 이용하여 원하는 정보를 추출
# <p>요소를 찾아오기
ps = soup.select('p') # 웹문서에서 모든 'p'요소를 찾아서 리스트로 제공
print('p요소의 개수:',len(ps))

# p요소들의 개수만큼 반복하면서 그 안에 써있는 글씨 출력
for p in ps:
    print("p요소의 글씨:",p.string)

# 이미지요소를 찾아서 src속성의 값을 추출하여 출력(id를 이용)
print('이미지의 경로:',soup.select_one('#aa').get('src'))
print()


# 예제2) 실사례 오늘의 코스피지수 (네이버 웹페이지 정보 추출)
response6 = requests.get('https://finance.naver.com/sise/sise_index.naver?code=KOSPI')
# print(response6.text)
# Beautofulsoup으로 읽어온 웹페이지에서 원하는 코스피 지수를 추출
soup= BeautifulSoup(response6.text,'html.parser')
element = soup.select_one('#now_value')
print('지금의 코스피 지수:', element.string)
