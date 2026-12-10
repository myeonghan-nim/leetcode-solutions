class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # 집합은 중복을 없애므로, 집합으로 바꿨을 때 원소 수가 줄면 같은 값이 두 번 이상 있다
        # 시간 복잡도: O(n)
        return len(set(nums)) < len(nums)
