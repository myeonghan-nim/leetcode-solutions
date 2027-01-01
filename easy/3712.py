class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        # 값마다 나온 횟수를 세고, 횟수가 k의 배수인 값만 횟수만큼 곱해 더한다
        # 시간 복잡도: O(n)
        return sum(num * count for num, count in Counter(nums).items() if count % k == 0)
