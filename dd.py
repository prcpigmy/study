with open('Lete.ini', 'r', encoding='utf-8') as f: #ini는 정보파일
    damage = f.readlines()
    damage = [int(i) for i in damage]
print(damage)