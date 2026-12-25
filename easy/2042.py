class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        # 토큰 중 숫자만 골라 직전 숫자보다 큰지 차례로 확인한다. 숫자는 모두 양수이므로 직전 값을 0으로 시작한다
        # 시간 복잡도: O(n)
        prev = 0
        for token in s.split():
            if token.isdigit():
                number = int(token)
                if number <= prev:
                    return False
                prev = number
        return True
