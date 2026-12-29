class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        # 정렬하면 두 개씩 묶인 앞의 수가 Alice, 뒤의 수가 Bob이 꺼낸 수다. Bob이 먼저 넣으므로 묶음마다 둘의 자리를 바꾼다
        # 시간 복잡도: O(n log n)
        nums.sort()
        for i in range(0, len(nums), 2):
            nums[i], nums[i + 1] = nums[i + 1], nums[i]
        return nums
