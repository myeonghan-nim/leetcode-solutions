class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        # 차의 시작점에 +1, 끝점 다음 칸에 -1을 적어 두고 앞에서부터 더해 가면 각 점을 덮은 차의 수가 된다. 그 수가 1 이상인 점을 센다. m은 가장 큰 좌표다
        # 시간 복잡도: O(n + m)
        diff = [0] * (max(end for _, end in nums) + 2)
        for start, end in nums:
            diff[start] += 1
            diff[end + 1] -= 1
        count = covering = 0
        for delta in diff:
            covering += delta
            count += covering > 0
        return count
