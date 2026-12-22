class Solution:
    def slowestKey(self, releaseTimes: list[int], keysPressed: str) -> str:
        # 키를 누른 시간은 직전 키를 뗀 시각과의 차이이고, (시간, 글자)가 가장 큰 것을 고르면 시간이 같을 때 사전순으로 뒤인 키가 남는다
        # 시간 복잡도: O(n)
        best = (releaseTimes[0], keysPressed[0])
        for i in range(1, len(keysPressed)):
            best = max(best, (releaseTimes[i] - releaseTimes[i - 1], keysPressed[i]))
        return best[1]
