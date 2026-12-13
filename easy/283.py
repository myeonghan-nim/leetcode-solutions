class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        # 0이 아닌 수를 만날 때마다 write 자리와 맞바꾸면, 0이 아닌 수는 순서대로 앞에 모이고 0은 뒤로 밀린다
        # 시간 복잡도: O(n)
        write = 0
        for i, num in enumerate(nums):
            if num:
                nums[write], nums[i] = num, nums[write]
                write += 1
