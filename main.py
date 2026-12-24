from character.charic import * #별은 DemonAvenger, lete, ini_read 등 다
#charic.py에서 전부를 가져옴.
#import 부분에서 클래스나 함수를 가져올 수 있음
from character.log import log_record #로그 기록용 #012
from character.log import log_record_error #에러 로그 기록용

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("logindata.json")
#000



def load_users():
    """logindata.json을 읽어 사용자 목록(list)으로 반환"""
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        raise SystemExit("logindata.json 형식이 잘못되었습니다. 파일을 확인해 주세요.")
    # 사용자 1명짜리 {...} 형식도 목록으로 바꿔서 처리
    return [data] if isinstance(data, dict) else data


def save_users(users):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)


def check_login(users, user_id, password):
    return any(u["user_id"] == user_id and u["password"] == password for u in users)


def sign_up(users):
    print("\n[회원가입]")
    while True:
        user_id = input("새 아이디: ").strip()
        if not user_id:
            print("아이디를 입력해 주세요.")
        elif any(u["user_id"] == user_id for u in users):
            print("이미 있는 아이디입니다.")
        else:
            break

    while True:
        password = input("새 비밀번호: ").strip()
        if password:
            break
        print("비밀번호를 입력해 주세요.")

    users.append({"user_id": user_id, "password": password})
    save_users(users)
    print("회원가입이 완료되었습니다.")





def login(): #004
    users = load_users()
    while True: 
        user_id = input("아이디를 입력하세요: ")
        log_record(user_id) #로그 기록
        password = input("비밀번호를 입력하세요: ")
        log_record(password) #로그 기록
        if check_login(users, user_id, password):
            print(f"로그인 성공! {user_id}님 환영합니다.")
            break
        print("아이디 또는 비밀번호가 일치하지 않습니다.")
        if input("회원가입 하시겠습니까? (y/n): ").strip().lower() == "y":
            sign_up(users)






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
    users = load_users()
    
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

        

