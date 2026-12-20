class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        # 길이 k인 창을 한 칸씩 밀면서 새로 들어온 수를 더하고 빠진 수를 빼 합의 최댓값을 구한다
        # 시간 복잡도: O(n)
        window_sum = sum(nums[:k])
        best = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            best = max(best, window_sum)
        return best / k
