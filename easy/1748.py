class Solution:
    def sumOfUnique(self, nums: List[int]) -> int:
        # 값마다 나온 횟수를 세어 한 번만 나온 값만 더한다
        # 시간 복잡도: O(n)
        counts = Counter(nums)
        return sum(num for num, count in counts.items() if count == 1)
