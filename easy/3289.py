class Solution:
    def getSneakyNumbers(self, nums: List[int]) -> List[int]:
        # 수마다 나온 횟수를 세어 두 번 나온 수를 고른다
        # 시간 복잡도: O(n)
        return [num for num, count in Counter(nums).items() if count == 2]
