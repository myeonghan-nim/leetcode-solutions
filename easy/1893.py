class Solution:
    def isCovered(self, ranges: List[List[int]], left: int, right: int) -> bool:
        # 구간의 시작에 +1, 끝 다음 칸에 -1을 기록한 뒤 누적하면 각 정수를 덮는 구간의 수가 된다. left부터 right까지 0인 정수가 없어야 한다
        # 시간 복잡도: O(n + right)
        changes = [0] * 52
        for start, end in ranges:
            changes[start] += 1
            changes[end + 1] -= 1

        covering = 0
        for num in range(1, right + 1):
            covering += changes[num]
            if num >= left and covering == 0:
                return False
        return True
