class Solution:
    def buttonWithLongestTime(self, events: List[List[int]]) -> int:
        # 바로 앞 시각과의 차이가 가장 큰 버튼을 찾는다. 차이가 같으면 인덱스가 작은 쪽이 이기도록 인덱스에 음수를 붙여 비교한다
        # 시간 복잡도: O(n)
        best = (0, 0)
        previous_time = 0
        for index, time in events:
            best = max(best, (time - previous_time, -index))
            previous_time = time
        return -best[1]
