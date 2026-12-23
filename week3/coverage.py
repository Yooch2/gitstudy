def grade(score, attendance):
    if score >= 60:
        if attendance >= 10:
            return "PASS"
        else:
            return "FAIL"
    return "FAIL"

# 문장 커버리지 : 모든 문장을 1번 이상 실행
#   -> grade(80, 15), grade(50, 0) 두 개면 모든 줄을 밟는다

# 분기(결정) 커버리지 : 모든 조건문의 True/False를 1번 이상
#   -> score>=60 의 T/F, attendance>=10 의 T/F 를 모두 거쳐야 한다
#   -> grade(80, 15) / grade(80, 5) / grade(50, 0)
