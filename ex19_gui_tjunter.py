# python desjtop GUI 만들기

# python 표준모듈인 tkinter 사용하기[표준모듈이기에 별도의 설치없이 import만 하면 사용가능하다.]
# Tkinter[Tk(툴킷) interface]

from tkinter import *
# 위젯 widget: 화면에 보이는 요소 - 일종의 액자처럼 네모난 박스 영역
# 컨테이너 위젯: Tk, Frame.
# 단순 위젯: Label, Button, Entry, Checjbytton, Canvas

#1] 최상위 윈도우 창 만들기
window = Tk() #객체생성

#3] 윈도우 창의 제목 설정
window.title('python gui')

#4] 창 크기 설정
window.geometry('400x200')# 너비 x 높이 (픽셀단위)
window.geometry('400x200+100+50')# 너비 x 높이 + x좌표 + y좌표
window.geometry('400x200-100-50')
window.geometry('500x500+200+200')

# 표시하기 (GUI에서는 print()로 출력되지 않는다글씨를 보여주는 위젯을 만들어야 한다.)
laber = Label(window,text = 'Hello.python GUI') #객체 생성
laber.pack() #창의 가운데 배치

# 글씨를 하나 더 보여주고 싶다면 또 다른 Label객체를 만들어서 배치해야한다.
laber2 = Label(window, text= 'nice', fg= 'blue', bg='yellow')
laber2.pack() #창의 가운데에 배치되며 위 라벨의 아래로 놓여진다.

# 라벨액자 크기 지정
label3 = Label(window, text='안녕', fg='white', bg="#050505", width=10, height=3) # 가로+새로
label3.pack()

# 라벨폰드 지정하기
label4 = Label(window, text='Have a good day 좋은 날',font='times 24 bold italic') #글꼴 크기 볼드체 이텔릭
label4.pack()
#------------------------------------------------------

# 버튼 만들기
btn = Button(window,text='눌러', padx=20, pady=5)
btn.pack()

# 버튼 눌렀을때 특정 기능(function)이 동작하도록 만들기

# 버튼 클릭시 동작할 코드 작성
def aaa():
    print('클릭했음') # vs코드와 콘솔창에 출력되는 글씨

btn2 = Button(window, text='click me', command=aaa) # command속성"-: 버튼 클릭시 실행시킬 함수 이름을 등록
btn2.pack()

# 버튼 클릭시에 라벨위젯이 보ㅗ여주는 글씨를 변결해보기
label5 = Label(window, text='hello world')
label5.pack()

def bbb():
    label5.config(text='clicked button')

btn3 = Button(window, text='change txet', command=bbb)
btn3.pack()
#------------------------------------------------

#7] 사용자로부터 한줄 텍스트를 입력받는 위젯 widget
entry = Entry(window)
entry.pack()
# 버튼 클릭시 반응할 함수 만들기
def ccc():
    #Entry 요소에 써있는 값을 가져오기
    value = entry.get()
    label6.config(text=value)

# 버튼 클릭했을 때 Entry에 써있는 글씨를 Lable요소에 보여주기
btn4 = Button(window, text= '입력받음',command=ccc)
btn4.pack()

label6 = Label(window, text='')
label6.pack()

#8 여러줄 입력받기 버튼 클릭시 입력된 글씨들을 경고창(메세지 창)으로 보여주기
text = Text(window, width= 30, height=3)
text.pack()


# import* 로는 하위모듈까지 가져오지 않는다 그래서 하뮈모듈은 추가 import필요하다.
from tkinter import messagebox

def ddd():
    value = text.get('1.0',END)# '1.0'첫번쪠 줄(1)의 첫번째 칸(0)에서부터 end는 끝위치까지 글자 읽어오기
    # 메세지창을 보여주는 객체가 있다. 추가 import가 필요
    messagebox.showinfo("안내글",value)

btn5 = Button(window, text='메세지 읽기', command=ddd)
btn5.pack()
    





#-------------------------------------------
#2] 화면에 보여주고 사용자의 이벤트에 반응하도록
window.mainloop()

#-------------------------------