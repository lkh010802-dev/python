# selenium : 사용저거 브라우저에서 수행하는 행동을 파이썬 코드가 대신 움직이도록 해주는 모듈 -- 웹 크롤러 or RPA 자동화 서비스 개발에 활용

#0. 설치
#pip install 

#1. 모듈사용
from selenium import webdriver as web
import time
from selenium.webdriver.common.by import By
#2. 크롬 웹드라이버 준비
chrome = web.Chrome()
chrome.get('https://www.naver.com')
 # 바로 꺼지니까 잠시 대기
time.sleep(2)

#셀레니움으로 웹브라우저에 사람ㅇ; 하는 행동을 대신 요청
# 3. 네이버위 검색어 입력창을 찾기
search_box = chrome.find_element(By.CLASS_NAME, "search_input")
# 키보드값 입력
search_box.send_keys('스타벅스')
time.sleep(2)

# 검색버튼 찾아서 클릭
search_button = chrome.find_element(By.ID,"search-btn")
search_button.click()
time.sleep(2)