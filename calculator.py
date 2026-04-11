# calculator.py
def add(a, b):
    """두 수를 더합니다"""
    return a + b

def subtract(a, b):
    """두 수를 뺍니다"""
    return a - b

def multiply(a, b):
    """두 수를 곱합니다"""
    return a * b

def divide(a, b):
    """두 수를 나눕니다"""
    if b == 0:
        return "0으로 나눌 수 없습니다"
    return a / b

if __name__ == "__main__":
    print("=== 계산기 테스트 ===")
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    print(f"10 / 5 = {divide(10, 5)}")
    print(f"10 / 0 = {divide(10, 0)}")