class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        # 바꾸고 정렬하면 짝수의 개수만큼 0이 나온 뒤 홀수의 개수만큼 1이 나온다. 홀수의 개수만 세면 정렬하지 않아도 된다
        # 시간 복잡도: O(n)
        odds = sum(num % 2 for num in nums)
        return [0] * (len(nums) - odds) + [1] * odds
