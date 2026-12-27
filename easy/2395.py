class Solution:
    def findSubarrays(self, nums: List[int]) -> bool:
        # 이웃한 두 수의 합을 집합에 담아 가다가, 이미 들어 있는 합을 만나면 True다
        # 시간 복잡도: O(n)
        seen = set()
        for a, b in zip(nums, nums[1:]):
            if a + b in seen:
                return True
            seen.add(a + b)
        return False
