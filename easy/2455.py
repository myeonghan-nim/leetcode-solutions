class Solution:
    def averageValue(self, nums: List[int]) -> int:
        # 짝수이면서 3의 배수인 수는 6의 배수이므로, 6의 배수만 모아 평균을 구하고 하나도 없으면 0을 돌려준다
        # 시간 복잡도: O(n)
        multiples = [num for num in nums if num % 6 == 0]
        return sum(multiples) // len(multiples) if multiples else 0
