class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        # 문제의 규칙 그대로 빈 리스트의 index[i] 자리에 nums[i]를 차례로 끼워 넣는다
        # 시간 복잡도: O(n²)
        target = []
        for num, i in zip(nums, index):
            target.insert(i, num)
        return target
