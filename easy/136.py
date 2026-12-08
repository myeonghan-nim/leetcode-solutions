class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # 같은 수를 두 번 XOR하면 0이 되고 XOR은 순서와 무관하므로, 전부 XOR하면 짝이 없는 수 하나만 남는다
        # 시간 복잡도: O(n)
        single = 0
        for num in nums:
            single ^= num
        return single
