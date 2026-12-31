class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:  # noqa: E741
        # 누적 합을 만들어 두면 부분 배열의 합은 두 누적 합의 차다. 길이가 l부터 r까지인 모든 부분 배열에서 0보다 큰 가장 작은 합을 찾는다
        # 시간 복잡도: O(n·(r - l + 1))
        prefix = [0]
        for num in nums:
            prefix.append(prefix[-1] + num)
        smallest = inf
        for length in range(l, r + 1):
            for end in range(length, len(prefix)):
                subarray_sum = prefix[end] - prefix[end - length]
                if subarray_sum > 0:
                    smallest = min(smallest, subarray_sum)
        return smallest if smallest < inf else -1
