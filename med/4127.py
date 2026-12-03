class Solution:
    def maxRevenue(self, positions: List[int], revenue: List[int], gap: int, boost: int) -> int:
        # 디지털 광고판을 세울 도시를 하나씩 정해 본다. 그 도시에서 2·gap 이상 떨어진 왼쪽과 오른쪽은 서로 영향을 주지 않으므로, 일반 광고판만 세울 때의 최대 수익을 앞쪽과 뒤쪽에서 미리 구해 두고 더한다
        # 시간 복잡도: O(n)
        n = len(positions)

        prefix = [0] * (n + 1)  # prefix[i] = 앞에서부터 도시 i개에 일반 광고판만 세울 때의 최대 수익
        left = 0
        for i in range(n):
            while left < i and positions[left] <= positions[i] - gap:
                left += 1
            prefix[i + 1] = max(prefix[i], revenue[i] + prefix[left])

        suffix = [0] * (n + 1)  # suffix[i] = 도시 i부터 끝까지에 일반 광고판만 세울 때의 최대 수익
        right = n
        for i in range(n - 1, -1, -1):
            while right > i + 1 and positions[right - 1] >= positions[i] + gap:
                right -= 1
            suffix[i] = max(suffix[i + 1], revenue[i] + suffix[right])

        best = prefix[n]  # 디지털 광고판을 하나도 세우지 않는 경우
        left = right = 0
        for i in range(n):  # 위치가 오름차순이라 두 경계는 뒤로 돌아가지 않는다
            while left < i and positions[left] <= positions[i] - 2 * gap:
                left += 1
            while right < n and (right <= i or positions[right] < positions[i] + 2 * gap):
                right += 1
            best = max(best, boost * revenue[i] + prefix[left] + suffix[right])
        return best
