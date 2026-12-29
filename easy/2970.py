class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        # 지우고 남는 것은 증가하는 접두사와 증가하는 접미사다. 접미사의 시작점 j를 앞으로 당기며, nums[j]보다 작게 끝나는 접두사의 수를 더한다. j가 앞으로 갈수록 nums[j]가 작아져 i는 줄어들기만 한다
        # 시간 복잡도: O(n)
        n = len(nums)
        i = 0
        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1
        if i == n - 1:
            return n * (n + 1) // 2
        # 접미사를 남기지 않을 때: 접두사를 0개부터 i + 1개까지 남길 수 있다
        count = i + 2
        j = n - 1
        while True:
            while i >= 0 and nums[i] >= nums[j]:
                i -= 1
            count += i + 2
            if nums[j - 1] >= nums[j]:
                break
            j -= 1
        return count
