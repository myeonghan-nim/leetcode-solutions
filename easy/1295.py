class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        # 수를 문자열로 바꿔 자릿수가 짝수인 것만 센다
        # 시간 복잡도: O(n)
        return sum(len(str(num)) % 2 == 0 for num in nums)
