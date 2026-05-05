
import loop.while_mission as wm
import fileio.fileio_mission as fm


def menu():
    prompt = '''
*** 파이썬 과제 1 ***
1. while 실습문제
2. fileio 실습문제
9. 과제 실행 테스트 끝내기
'''
    while True:
        print(prompt)
        num = int(input())
        if num == 1:
            wm.sungjuk_process()
        if num == 2:
            fm.emp_process()
        if num == 9:
            break

if __name__=='__main__':
    menu()