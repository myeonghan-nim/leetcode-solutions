class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
        # 1을 맨 앞으로, n을 맨 뒤로 옮기는 데 드는 교환 횟수는 각각 앞과 뒤까지의 거리다
        # 시간 복잡도: O(n)
        n = len(nums)
        first, last = nums.index(1), nums.index(n)
        # 1이 n보다 뒤에 있으면 둘이 서로를 지나치는 교환 한 번이 양쪽에 함께 쓰인다
        return first + (n - 1 - last) - (first > last)
