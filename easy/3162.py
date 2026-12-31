class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        # nums2의 값마다 k를 곱한 수의 배수를 차례로 짚으며 nums1에 몇 번 나오는지 더한다. 같은 값은 묶어서 한 번만 계산한다. M은 nums1의 최댓값이다
        # 시간 복잡도: O(n + m + M log M)
        counts1 = Counter(nums1)
        largest = max(nums1)
        pairs = 0
        for num, count in Counter(nums2).items():
            divisor = num * k
            pairs += count * sum(counts1[multiple] for multiple in range(divisor, largest + 1, divisor))
        return pairs
