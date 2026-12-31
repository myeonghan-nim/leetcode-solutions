class Solution:
    def minimumChairs(self, s: str) -> int:
        # 들어오면 1을 더하고 나가면 1을 빼며 현재 인원을 따라간다. 인원이 가장 많았던 순간의 수가 필요한 의자 수다
        # 시간 복잡도: O(n)
        people = chairs = 0
        for event in s:
            people += 1 if event == "E" else -1
            chairs = max(chairs, people)
        return chairs
