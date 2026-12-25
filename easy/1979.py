class Solution:
    def findGCD(self, nums: List[int]) -> int:
        # 배열에서 가장 작은 수와 가장 큰 수를 찾아 둘의 최대공약수를 구한다
        # 시간 복잡도: O(n)
        return gcd(min(nums), max(nums))
