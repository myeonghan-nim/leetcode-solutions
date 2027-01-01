class Solution:
    def firstUniqueEven(self, nums: List[int]) -> int:
        # 값마다 나온 횟수를 먼저 세고, 앞에서부터 한 번만 나온 짝수를 찾는다
        # 시간 복잡도: O(n)
        counts = Counter(nums)
        for num in nums:
            if num % 2 == 0 and counts[num] == 1:
                return num
        return -1
