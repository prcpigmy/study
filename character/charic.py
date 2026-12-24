#캐릭터관련된 것을 모아둠 010

from character.log import log_record_error


def ini_read(name): #007 가변변수를 넣어서 불러올 파일을 바꿀 수 있음.

    try:
        with open(f'character/{name}.ini', 'r', encoding='utf-8') as f:
            damage = f.readlines()
            damage = [int(i) for i in damage]
        return damage #리스트가 들어감. 그런데 공백 들어감
    except FileNotFoundError as e: #예외, ini 파일이 없어도 안정적으로 돌아가게 예외처리를 함.
        log_record_error(f"Error: {e}") #파일 없는 에러를 로그로 기록
        with open(f'character/{name}.ini', 'w', encoding='utf-8') as f:
            for i in range(3):
                f.write("0\n")
            return [0, 0, 0]


class Interface(): #인터페이스 밑에 함수명을 똑같이 써서 함수 이름을 정의해서 상속시킴 #다른 이름써서 스킬쓰지마라고 강제하는 용도
    #008
    def __init__(self):
        self.damagelist = None
    def _1st_skill(self):
        pass
    def _2nd_skill(self):
        pass
    def _3rd_skill(self): #009
        pass


class DemonAvenger():

    def __init__(self):
        self.damagelist = ini_read("DemonAvenger")
    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}") #007

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")
    def _4th_skill(self): #009
        for i in range(5):
            print(f"데미지 {self.damagelist[3]}")


class lete():

    def __init__(self):
        self.damagelist = ini_read("lete")

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(4):
            print(f"데미지 {self.damagelist[2]}")
    def _4th_skill(self): #009
        for i in range(5):
            print(f"데미지 {self.damagelist[3]}")

class Len(): #010

    def __init__(self):
        self.damagelist = ini_read("Len")

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(5):
            print(f"데미지 {self.damagelist[2]}")
    def _4th_skill(self): #009
        for i in range(8):
            print(f"데미지 {self.damagelist[3]}")


class Arc(): #010

    def __init__(self):
        self.damagelist = ini_read("Arc")

    def _1st_skill(self):
        for i in range(2):
            print(f"데미지 {self.damagelist[0]}")

    def _2nd_skill(self):
        for i in range(3):
            print(f"데미지 {self.damagelist[1]}")

    def _3rd_skill(self): #009
        for i in range(6):
            print(f"데미지 {self.damagelist[2]}")

    def _4th_skill(self): #009
        for i in range(10):
            print(f"데미지 {self.damagelist[3]}")