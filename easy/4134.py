class Solution:
    def simulateArray(self, nums: List[int], k: int) -> List[int]:
        # 지문대로 k번 반복한다. 모든 변화는 동시에 일어나므로 복사본에만 쓰고 비교는 이전 배열로 한다
        # 시간 복잡도: O(n·k)
        for _ in range(k):
            updated = nums[:]
            for i in range(1, len(nums)):
                if nums[i] > nums[i - 1]:
                    updated[i] += 1
                if nums[i - 1] <= nums[i]:
                    updated[i - 1] -= 1
            nums = updated
        return nums
