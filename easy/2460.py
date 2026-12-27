class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        # 앞에서부터 이웃한 두 값이 같으면 앞을 두 배로, 뒤를 0으로 바꾼다. 그다음 0이 아닌 값만 순서대로 모으고 남은 자리를 0으로 채운다
        # 시간 복잡도: O(n)
        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        non_zeros = [num for num in nums if num]
        return non_zeros + [0] * (len(nums) - len(non_zeros))
