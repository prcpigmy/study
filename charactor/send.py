input_string = input("Enter a string to append to the file: ")

with open("medium.txt", 'a', encoding = 'utf-8') as f: #변수에 파일 객체를 넣음
    f.write(f'{input_string}\n') #입력받은 문자열을 파일에 저장, 줄바꿈 추가