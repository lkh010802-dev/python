#나만의 모듈 만들기
#1) 별도의 파일(module_a.py)에 함수와 변수를 만들어 사용하기

# 다른 모듈(파아썬 파일)의 변수와 함수를 사용하려면 import 사용
import modules.module_a as module_a
print(module_a.title)
module_a.show()
print()

# 특정 모듈의 모든 변수롸 함수를 쉽게 사용하고 싶다면.
from modules.module_a import *
print(title)
show()
print()
#------------------------------------------------------

import modules.aaa
print(modules.aaa.title)
modules.aaa.show()
print()

#------------------------------------------------------

# 모듈을 import한다는 것은 사실 그 파이썬파일.py을 실행한다는 것이다.
from modules.bbb import display, output

# 만약 어떤 함수를 해당 파이썬 파일에서 실행할때만 호출되도록 하고 싶다면?
# 즉 import 할 때 실행 안하고 이 모듈파일을 직접 실행할 때만 호출죄도록 하고 싶다면,
# 파이썬의 내장된 특별한 변수__name__를 활용 

# __name__ 변수는 이 파일을 실행하는 주체가 누구인지 확인이 가능하다.
# 이 파일 자체를 실행하면 "__name__"라는 문자열이 출력
# 만약 모듈 import로 실행이 되면 그 모듈명으로 출력
print(__name__)
# output()함수를 이 파일을 직접 실행할때만 호출하고 import될떄는 안되도록 한다면??
if __name__ == '__main__':
    output()
print()
#----------------------------------------------------------

# _(언더스코어)를 변수명에 사용하면 import*로 가져올 때 제외된다.
from modules import ccc
print(ccc.title)
print(ccc._message)

from modules.ccc import *
print(title)
# print(_massage) import*일 때 제외, 허나 직접 대상을 명시하면 ok _

