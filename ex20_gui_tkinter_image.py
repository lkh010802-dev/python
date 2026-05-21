# image widget

from tkinter import*

window = Tk()
# 사이즈 지정이 없으면 안에 내용물을 감쌀만큼의 사이즈 만큼 나온다.
# 이미지파일을 불러와서 TKINTER에서 사용 [.JPG는 tkinter가 불러오지 못하낟.]
img= PhotoImage(file='Projects/images/ms17.png').subsample(2)
# 위 이미지를 보여주는 전용 widget은 없지만 대신 글씨를 보여주던 Label이용
laber = Label(window, image = img)
laber.pack()

# jpg를 보여주고 싶다면 외부 모듈이 추가로 필요함
# 파이썬의 이미지작업에 특화된 라이브러리 pillow(python image library)
# 외부모듈 설치 필요
# pip install pillow

#사용
from PIL import Image, ImageTk # tkinter애서 pillow의 이미지를 인식하도록
# PIL 라이브러리로 이미지, 불러오기 [jpg파일도 가능]
pil_image=Image.open('Projects/images/newyork.jpg')
# 사이즈 조정
pil_image=pil_image.resize((300,250),Image.LANCZOS) # 사이즈를 큐플로 품질옵션으로

#pillow를 tkiner용 image로 변환

img2= ImageTk.PhotoImage(image=pil_image)

#이미지 액자에 사진 보여주기
label2 = Label(window, image=img2)
label2.pack()

# 버튼 클릭할 떄 이미지 변경
pil_image = Image.open('Projects/images/sydney.jpg')
pil_image= pil_image.resize((300,250),Image.LANCZOS)
img3=ImageTk.PhotoImage(image=pil_image)

def eee():
    img= label2.cget('image')# image 속성값 취득
    if img == str(img2):
        label2.config(image=img3)
    else:
        label2.config(image=img2)

        
btn= Button(window, text='change image',command=eee)
btn.pack()

window.mainloop()
