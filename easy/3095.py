class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        # OR은 되돌릴 수 없으므로 구간 안에서 비트 자리마다 1의 개수를 세어 둔다. 오른쪽 끝을 늘리다가 OR이 k 이상이면 길이를 기록하며 왼쪽 끝을 당기고, 개수가 0이 된 자리만 OR에서 끈다. b는 비트 수다
        # 시간 복잡도: O(n·b)
        BITS = max(nums).bit_length()
        bit_counts = [0] * BITS
        shortest = inf
        current_or = left = 0
        for right, num in enumerate(nums):
            current_or |= num
            for bit in range(BITS):
                bit_counts[bit] += num >> bit & 1
            while left <= right and current_or >= k:
                shortest = min(shortest, right - left + 1)
                for bit in range(BITS):
                    if nums[left] >> bit & 1:
                        bit_counts[bit] -= 1
                        if bit_counts[bit] == 0:
                            current_or ^= 1 << bit
                left += 1
        return shortest if shortest < inf else -1
