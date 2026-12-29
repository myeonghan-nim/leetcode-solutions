class Solution:
    def countBeautifulPairs(self, nums: List[int]) -> int:
        # 앞에서 본 수들의 첫 자리 숫자를 종류별로 세어 두고, 지금 수의 끝자리와 서로소인 첫 자리 숫자의 개수를 더한다. 숫자는 9가지뿐이라 수마다 일정한 횟수만 확인한다
        # 시간 복잡도: O(n)
        first_digit_counts = [0] * 10
        pairs = 0
        for num in nums:
            last_digit = num % 10
            pairs += sum(first_digit_counts[digit] for digit in range(1, 10) if gcd(digit, last_digit) == 1)
            first_digit_counts[int(str(num)[0])] += 1
        return pairs
