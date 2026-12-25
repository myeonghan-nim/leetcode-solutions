class Solution:
    def arraySign(self, nums: List[int]) -> int:
        # 곱을 직접 구하지 않고 부호만 따라간다. 0이 하나라도 있으면 곱은 0이고, 음수를 만날 때마다 부호가 뒤집힌다
        # 시간 복잡도: O(n)
        sign = 1
        for num in nums:
            if num == 0:
                return 0
            if num < 0:
                sign = -sign
        return sign
