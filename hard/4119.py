class Solution:
    def minSetBits(self, nums: List[int], k: int) -> int:
        # y가 유효하다는 것은 어떤 구간 AND 값도 y가 고르지 않은 비트들 안에 통째로 들어가지 않는다는 뜻이다. 값이 17비트 이하이므로 '이 마스크의 부분집합인 AND 값이 있는가'를 부분집합 DP로 모든 마스크에 대해 구한다
        # 시간 복잡도: O(n + b·2^b), b = max(nums)의 비트 수
        n = len(nums)
        prefix = nums[:]  # prefix[i] = 길이 k 블록의 시작부터 i까지의 AND
        for i in range(1, n):
            if i % k:
                prefix[i] &= prefix[i - 1]
        suffix = nums[:]  # suffix[i] = i부터 그 블록의 끝까지의 AND
        for i in range(n - 2, -1, -1):
            if (i + 1) % k:
                suffix[i] &= suffix[i + 1]

        bits = max(nums).bit_length()
        has_subset = [False] * (1 << bits)
        for i in range(n - k + 1):
            has_subset[suffix[i] & prefix[i + k - 1]] = True  # 길이 k 구간은 블록 경계를 많아야 한 번 넘으므로 앞 블록의 뒷부분과 뒤 블록의 앞부분으로 나뉜다
        if has_subset[0]:
            return -1

        for bit in range(bits):
            step = 1 << bit
            for mask in range(1 << bits):
                if mask & step and has_subset[mask ^ step]:
                    has_subset[mask] = True

        full = (1 << bits) - 1
        return min(y.bit_count() for y in range(1, 1 << bits) if not has_subset[full ^ y])
