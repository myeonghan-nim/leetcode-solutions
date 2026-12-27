class Solution:
    def arithmeticTriplets(self, nums: List[int], diff: int) -> int:
        # nums를 집합에 담아 두고, 각 수를 가운데 값으로 삼아 diff만큼 작은 수와 큰 수가 모두 있는지 확인한다
        # 시간 복잡도: O(n)
        seen = set(nums)
        return sum(num - diff in seen and num + diff in seen for num in nums)
