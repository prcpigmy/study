from datetime import datetime

now = datetime.now()

def log_record(i): #함수 만들고 입력값이 로그로 찍혀서 파라미터 잡아둠
    with open('log.txt', 'a', encoding='utf-8') as f:
        f.write(f"[{now}] {i}\n") #로그 기록

def log_record_error(i): #함수 만들고 입력값이 로그로 찍혀서 파라미터 잡아둠
    with open('log.txt', 'a', encoding='utf-8') as f:
        f.write(f"[{now}] {i}\n") #로그 기록


import json

def save_login_data(data):
    with open("logindata.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)