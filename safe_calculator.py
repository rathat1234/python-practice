# safe_calculator.py
class SafeCalculator:
    # """예외 처리가 적용된 안전한 계산기"""
    
    def __init__(self):
        self.history = []
    
    def divide(self, a, b):
        # """나눗셈 (0으로 나누기 예외 처리)"""
        try:
            result = a / b
            self.history.append(f"{a} / {b} = {result}")
            return result
        except ZeroDivisionError:
            error_msg = "오류: 0으로 나눌 수 없습니다."
            self.history.append(f"{a} / {b} = {error_msg}")
            return error_msg
        except TypeError:
            error_msg = "오류: 숫자만 입력하세요."
            self.history.append(f"{a} / {b} = {error_msg}")
            return error_msg
    
    def power(self, base, exponent):
        # """거듭제곱 (오버플로우 예외 처리)"""
        try:
            if abs(base) > 1000 or abs(exponent) > 100:
                raise ValueError("너무 큰 수는 계산할 수 없습니다.")
            result = base ** exponent
            self.history.append(f"{base} ** {exponent} = {result}")
            return result
        except ValueError as e:
            error_msg = f"오류: {str(e)}"
            self.history.append(error_msg)
            return error_msg
        except OverflowError:
            error_msg = "오류: 결과값이 너무 큽니다."
            self.history.append(error_msg)
            return error_msg
    
    def safe_input(self, prompt):
        # """안전한 숫자 입력"""
        while True:
            try:
                user_input = input(prompt)
                if user_input.lower() == 'q':
                    return None
                number = float(user_input)
                return number
            except ValueError:
                print("잘못된 입력입니다. 숫자를 입력하세요. (종료: q)")
    
    def show_history(self):
        # """계산 기록 출력"""
        print("\n=== 계산 기록 ===")
        if not self.history:
            print("기록이 없습니다.")
        else:
            for i, record in enumerate(self.history, 1):
                print(f"{i}. {record}")
    
    def read_from_file(self, filename):
        # """파일에서 숫자 읽기 (파일 예외 처리)"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                numbers = []
                for line in f:
                    try:
                        num = float(line.strip())
                        numbers.append(num)
                    except ValueError:
                        print(f"경고: '{line.strip()}'는 숫자가 아닙니다. 건너뜁니다.")
                return numbers
        except FileNotFoundError:
            print(f"오류: '{filename}' 파일을 찾을 수 없습니다.")
            return []
        except PermissionError:
            print(f"오류: '{filename}' 파일에 접근 권한이 없습니다.")
            return []
        except Exception as e:
            print(f"예상치 못한 오류: {str(e)}")
            return []
        finally:
            print("파일 읽기 작업 완료.")


# 테스트 코드
if __name__ == "__main__":
    calc = SafeCalculator()
    
    print("=== 안전한 계산기 테스트 ===\n")
    
    # 1. 정상적인 나눗셈
    print(f"10 / 2 = {calc.divide(10, 2)}")
    
    # 2. 0으로 나누기
    print(f"10 / 0 = {calc.divide(10, 0)}")
    
    # 3. 잘못된 타입
    print(f"10 / 'abc' = {calc.divide(10, 'abc')}")
    
    # 4. 정상적인 거듭제곱
    print(f"\n2 ** 10 = {calc.power(2, 10)}")
    
    # 5. 너무 큰 수
    print(f"1000 ** 1000 = {calc.power(1000, 1000)}")
    
    # 6. 큰 결과값
    print(f"999 ** 99 = {calc.power(999, 99)}")
    
    # 7. 계산 기록 출력
    calc.show_history()
    
    # 8. 파일 읽기 테스트
    print("\n=== 파일 읽기 테스트 ===")
    numbers = calc.read_from_file("numbers.txt")  # 없는 파일
    print(f"읽은 숫자들: {numbers}")
    
    # 9. 대화형 입력 테스트 (주석 해제해서 사용)
    # print("\n=== 대화형 계산기 ===")
    # print("종료하려면 'q'를 입력하세요.\n")
    # a = calc.safe_input("첫 번째 숫자: ")
    # if a is not None:
    #     b = calc.safe_input("두 번째 숫자: ")
    #     if b is not None:
    #         print(f"\n결과: {calc.divide(a, b)}")