from character.charic import * #별은 DemonAvenger, lete, ini_read 등 다
#charic.py에서 전부를 가져옴.
#import 부분에서 클래스나 함수를 가져올 수 있음
from character.log import log_record #로그 기록용 #012
from character.log import log_record_error #에러 로그 기록용
from character.log import save_login_data #로그 데이터 저장용




#000

dp = {'fromis9': '1234'}
#키는 아이디, 값은 비번

def login(): #004
    while True: 
        user_id = input("아이디를 입력하세요: ")
        log_record(user_id) #로그 기록
        password = input("비밀번호를 입력하세요: ")
        log_record(password) #로그 기록
        if dp.get(user_id) == password: #if user_id not in dp:
            print("로그인 성공")
            save_login_data({'user_id': user_id, 'password': password})
            return
        else:
            print("아이디 또는 비밀번호가 틀렸습니다.")






def choice():
    i = input("캐릭터를 선택하세요 (데몬어벤저, 레테, 렌, 아크): ")
    log_record(i) #로그 기록
    if i == '데몬어벤저':
        return DemonAvenger()
    elif i == '레테':
        return lete()
    elif i == '렌':
        return Len()
    elif i == '아크':
        return Arc()
    else: #006
        print("잘못된 입력입니다. 다시 선택해주세요.")
        return choice() # 리턴 초이스 없애고 while True:로 묶어도 됨. 


#비번 아이디 틀리면 작동 안하게. 이대로는 아래 구문들이 작동한다. 게임 끄게는 하지 말고, 아카이브 남겨라.

def main(charic): #002

    i = input()
    log_record(i) 

    if i == '1':
        print("전진")
    elif i == '2':
        print("후진")
    elif i == '3':
        print("점프")
    elif i == '4':
        print("하단 점프")
    elif i == '5':
        print("공격")
    elif i == 'q':
        charic._1st_skill()
    elif i == 'w':
        charic._2nd_skill()
    elif i == 'e': #009
        charic._3rd_skill()
    elif i == 'r': #009
        charic._4th_skill()

    elif i == '0': #003
        return 0





if __name__ == "__main__": #002 실행 구문
    
    
    login() #004
    charic = choice()

    flag = True
    while flag:
        main_ = main(charic) 
        #가독성을 위해 main() 함수를 호출합니다. 실행구문에 함수를 물려서 처음 보는 코드를 함수를 추적하며 파악한다. 
        # 파이썬의 가비지 컬렉터 땜에 flag 가능
        #다른 입력이면 main_ = None이 되므로 if문에 걸리지 않음

        #main charic = charic = choice        
        if main_ == 0:
            flag = False #대신 break 넣어도 됨
    print('게임을 종료합니다') #003


        
        #껐다가 켜면 없어지기에 파일에 저장

        

