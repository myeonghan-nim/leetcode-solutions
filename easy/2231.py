class Solution:
    def largestInteger(self, num: int) -> int:
        # 짝수 숫자와 홀수 숫자를 따로 정렬해 두고, 앞자리부터 원래 숫자의 홀짝에 맞는 쪽에서 가장 큰 것을 꺼내 채운다. d는 num의 자릿수다
        # 시간 복잡도: O(d log d)
        digits = list(map(int, str(num)))
        evens = sorted(digit for digit in digits if digit % 2 == 0)
        odds = sorted(digit for digit in digits if digit % 2 == 1)

        result = 0
        for digit in digits:
            largest = odds.pop() if digit % 2 else evens.pop()
            result = result * 10 + largest
        return result
