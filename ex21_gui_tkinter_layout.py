# tkinter 에서 widget들을 배치하는 3가지 방법
# pack(), grid(), place()

#0. 파이썬의 GuI프로그램 용 표준모듈이 있다
from tkinter import *

#1. 최상위 윈도우 만들기
window = Tk()
window.title('gui layout')
window.geometry('400x300+100+50') #너비,높이,x,y
window.resizable(False,False)

#3. 위젯들을 배치한다. 3가지 방법

#1) pack(): 차례대로 놓여지는 방식(다른 위젯위에 놓여지지 않는다.)
btn1 = Button(window, text='버튼 #1')
btn1.pack(side='left',anchor="n")

btn2 = Button(window, text= '버튼 #2')
btn2.pack(side="right",fill="y")

btn3 = Button(window, text='버튼 #3')
btn3.pack(side='top',anchor='e')

btn4 = Button(window,text='버튼 #4')
btn4.pack(side='bottom', fill='x')

# 갗은 위치에 다른 위젯이 있는다면 그 옆 위, 아래에 배치

btn5 = Button(window, text='버튼 #5')
btn5.pack(side='bottom')

#2) place(): 절대 위치 지정 좌표로 위치를 지정(겹칠 수 있다)
btn6 = Button(window,text='버튼 #6')
btn6.place(x=50,y=50)

btn7 = Button(window,text='버튼 #7')
btn7.place(x=70,y=70)

btn8 = Button(window,text='버튼 #8')
btn8.place(x=0,y=275)

#3) Frame 위젯을 활용 window안에 판넬을 만들어 주는 위젯(일부 영역을 만들 때 사용)

frame =Frame(window, width=300, height=150)
frame.place(x=0, y=150)

b1 = Button(frame, text='#1')
b1.grid(row=0, column= 0)

b2 = Button(frame, text='#2')
b2.grid(row=0, column= 1)

b3 = Button(frame, text='#3')
b3.grid(row=0, column= 2)

b4 = Button(frame, text='#4')
b4.grid(row=1, column= 0, rowspan=2, sticky= W+E+N+S)

b5 = Button(frame, text='#5')
b5.grid(row=1, column= 1)

b6 = Button(frame, text='#6')
b6.grid(row=1, column= 2)

b7 = Button(frame, text='#7')
b7.grid(row=2, column= 1, columnspan=2, sticky= W+E)







#2. 윈도우를 화면에 보여주고 시용자의 이벤트를 감지하도록
window.mainloop()