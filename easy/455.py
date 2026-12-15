class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        # 아이와 쿠키를 모두 오름차순으로 정렬하고 작은 쿠키부터 본다. 지금 쿠키로 욕심이 가장 작은 남은 아이를 만족시킬 수 있으면 주고, 아니면 그 쿠키는 누구에게도 못 주므로 버린다
        # 시간 복잡도: O(n log n + m log m)
        g.sort()
        s.sort()
        content = 0
        for cookie in s:
            if content < len(g) and cookie >= g[content]:
                content += 1
        return content
