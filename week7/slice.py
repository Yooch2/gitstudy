s = "ABCDEFG"
#    0123456
#   -7-6-5-4-3-2-1

print(s[2:5])      # CDE     : 2번부터 5번 '앞'까지
print(s[:3])       # ABC     : 처음부터
print(s[4:])       # EFG     : 끝까지
print(s[-3:])      # EFG     : 뒤에서 3번째부터 끝까지
print(s[::2])      # ACEG    : 2칸씩 건너뛰기
print(s[::-1])     # GFEDCBA : 통째로 뒤집기
print(s[5:1:-1])   # FEDC    : 역방향으로 5번부터 1번 앞까지
