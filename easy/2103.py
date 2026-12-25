class Solution:
    def countPoints(self, rings: str) -> int:
        # 두 글자씩 읽어 막대마다 꽂힌 고리의 색을 집합으로 모으고, 세 가지 색이 모두 있는 막대를 센다
        # 시간 복잡도: O(n)
        colors_by_rod = defaultdict(set)
        for i in range(0, len(rings), 2):
            colors_by_rod[rings[i + 1]].add(rings[i])
        return sum(len(colors) == 3 for colors in colors_by_rod.values())
