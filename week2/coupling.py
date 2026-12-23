# 공통 결합도(Common Coupling) - 나쁜 예
# 전역 변수를 여러 모듈이 같이 참조한다
tax_rate = 0.1
total = 0

def add_item(price):
    global total
    total += price + (price * tax_rate)   # 전역 변수 2개에 직접 의존

def print_total():
    global total
    print(total)                           # 역시 전역 변수에 의존


# 자료 결합도(Data Coupling) - 좋은 예
# 필요한 값만 파라미터로 주고받는다
def calc_price(price, rate):
    return price + (price * rate)

def sum_items(prices, rate):
    return sum(calc_price(p, rate) for p in prices)

print(sum_items([1000, 2000, 3000], 0.1))   # 6600.0
