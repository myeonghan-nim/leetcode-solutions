class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        # 나누는 수마다 나누어떨어지는 nums의 개수를 세고, 점수가 더 높거나 점수가 같으면서 더 작은 수로 답을 바꾼다
        # 시간 복잡도: O(n·m)
        best_score = -1
        best_divisor = 0
        for divisor in divisors:
            score = sum(num % divisor == 0 for num in nums)
            if score > best_score or (score == best_score and divisor < best_divisor):
                best_score, best_divisor = score, divisor
        return best_divisor
