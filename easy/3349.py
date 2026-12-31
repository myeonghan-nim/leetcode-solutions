class Solution:
    def hasIncreasingSubarrays(self, nums: List[int], k: int) -> bool:
        # 증가 구간의 길이를 센다. 한 구간의 길이가 2k 이상이면 반으로 나눠 쓸 수 있고, 이웃한 두 구간의 길이가 모두 k 이상이면 경계에서 하나씩 쓸 수 있다
        # 시간 복잡도: O(n)
        previous_run = 0
        current_run = 1
        for i in range(1, len(nums)):
            if nums[i] > nums[i - 1]:
                current_run += 1
            else:
                previous_run, current_run = current_run, 1
            if current_run >= 2 * k or min(previous_run, current_run) >= k:
                return True
        return False
