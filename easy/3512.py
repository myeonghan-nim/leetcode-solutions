class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        # 한 번에 합이 1씩 줄어들므로, 합을 k로 나눈 나머지만큼 줄이면 처음으로 k의 배수가 된다
        # 시간 복잡도: O(n)
        return sum(nums) % k
