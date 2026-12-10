class Solution:
    def summaryRanges(self, nums: List[int]) -> List[str]:
        # 바로 앞 수보다 1 큰 수는 현재 구간을 늘리고, 아니면 새 구간을 연다
        # 시간 복잡도: O(n)
        ranges = []  # [시작, 끝] 쌍
        for num in nums:
            if ranges and ranges[-1][1] + 1 == num:
                ranges[-1][1] = num
            else:
                ranges.append([num, num])
        return [str(start) if start == end else f"{start}->{end}" for start, end in ranges]
