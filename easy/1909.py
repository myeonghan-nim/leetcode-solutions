class Solution:
    def canBeIncreasing(self, nums: List[int]) -> bool:
        # 처음으로 증가가 깨지는 자리 i(nums[i - 1] >= nums[i])를 찾으면 지울 후보는 nums[i - 1]과 nums[i]뿐이다. 둘 중 하나를 지운 배열이 증가하는지 확인한다
        # 시간 복잡도: O(n)
        def is_increasing(arr: List[int]) -> bool:
            return all(a < b for a, b in zip(arr, arr[1:]))

        for i in range(1, len(nums)):
            if nums[i - 1] >= nums[i]:
                return is_increasing(nums[: i - 1] + nums[i:]) or is_increasing(nums[:i] + nums[i + 1 :])
        return True
