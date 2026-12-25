class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        # 태어난 해에 +1, 죽은 해에 -1을 기록한 뒤 연도순으로 누적하면 해마다의 인구가 된다. 인구가 더 커질 때만 답을 바꿔 가장 이른 해를 남긴다
        # 시간 복잡도: O(n)
        FIRST_YEAR = 1950
        changes = [0] * 101
        for birth, death in logs:
            changes[birth - FIRST_YEAR] += 1
            changes[death - FIRST_YEAR] -= 1

        population = max_population = 0
        max_year = FIRST_YEAR
        for offset, change in enumerate(changes):
            population += change
            if population > max_population:
                max_population, max_year = population, FIRST_YEAR + offset
        return max_year
