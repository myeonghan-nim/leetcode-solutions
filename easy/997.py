class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        # 믿는 사람은 1점을 잃고 믿음을 받는 사람은 1점을 얻게 하면, 판사만 점수가 n - 1이 된다
        # 시간 복잡도: O(n + t)
        score = [0] * (n + 1)
        for truster, trusted in trust:
            score[truster] -= 1
            score[trusted] += 1
        for person in range(1, n + 1):
            if score[person] == n - 1:
                return person
        return -1
