
# 문제
# 문자열 S를 입력받은 후에, 각 문자를 R번 반복해 새 문자열 P를 만든 후 출력하는 프로그램을 작성하시오. 
# 즉, 첫 번째 문자를 R번 반복하고, 두 번째 문자를 R번 반복하는 식으로 P를 만들면 된다. 
# S에는 QR Code "alphanumeric" 문자만 들어있다.
# QR Code "alphanumeric" 문자는 0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ\$%*+-./: 이다.

# 입력
# 첫째 줄에 테스트 케이스의 개수 T(1 ≤ T ≤ 1,000)가 주어진다. 
# 각 테스트 케이스는 반복 횟수 R(1 ≤ R ≤ 8), 문자열 S가 공백으로 구분되어 주어진다. 
# S의 길이는 적어도 1이며, 20글자를 넘지 않는다. 

# 출력
# 각 테스트 케이스에 대해 P를 출력한다.

# 어떻게 접근할 것인가?
# 1. 테스트 케이스의 개수 s 만큼 반복문을 실행시킨다.
# 2. 각 반복문마다 a,b의 형태로 r과 s를 저장한다.
# 3. 리스트 컴프리헨션으로 s가 r번 반복된 리스트를 만들고 출력한다.

# t = int(input())

# for i in range(t):
#     r, s = map(str, input().split())
#     print(''.join([j * int(r) for j in s]))

# 개선할점
# 입력을 문자열로 저장하니, map은 불필요한 동작이였다.
# input() 함수의 작동방식에 관한 이해가 부족하였다. 
# input은 기본적으로 입력을 문자열로 받는다는걸 숙지해두자.

# 개선한 코드

t = int(input())

for i in range(t):
    r, s = input().split()
    print(''.join([j * int(r) for j in s]))