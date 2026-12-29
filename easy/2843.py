class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        # 범위의 수를 하나씩 문자열로 바꿔, 자릿수가 짝수이면서 앞 절반과 뒤 절반의 숫자 합이 같은 것을 센다. n은 범위에 든 수의 개수, d는 자릿수다
        # 시간 복잡도: O(n·d)
        count = 0
        for num in range(low, high + 1):
            digits = str(num)
            half, remainder = divmod(len(digits), 2)
            if remainder == 0 and sum(map(int, digits[:half])) == sum(map(int, digits[half:])):
                count += 1
        return count
