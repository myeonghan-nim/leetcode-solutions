class Solution:
    def minimizeSum(self, nums: List[int]) -> int:
        # 바꾼 원소를 남은 원소와 같은 값으로 두면 최소 점수는 0이 되므로 최대 점수(max - min)만 줄이면 된다. 큰 쪽 둘, 작은 쪽 둘, 양쪽 하나씩을 없애는 세 경우 중 최솟값이며, 정렬 없이 최소·최대 세 개씩만 추적한다
        # 시간 복잡도: O(n)
        lo1 = lo2 = lo3 = float("inf")
        hi1 = hi2 = hi3 = float("-inf")

        for x in nums:
            if x <= lo1:
                lo1, lo2, lo3 = x, lo1, lo2
            elif x <= lo2:
                lo2, lo3 = x, lo2
            elif x < lo3:
                lo3 = x

            if x >= hi1:
                hi1, hi2, hi3 = x, hi1, hi2
            elif x >= hi2:
                hi2, hi3 = x, hi2
            elif x > hi3:
                hi3 = x

        return min(hi1 - lo3, hi2 - lo2, hi3 - lo1)
