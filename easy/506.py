class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        # 점수가 높은 순으로 선수 인덱스를 정렬하고, 등수에 따라 메달 이름이나 등수 문자열을 그 자리에 넣는다
        # 시간 복잡도: O(n log n)
        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
        answer = [""] * len(score)
        for place, athlete in enumerate(sorted(range(len(score)), key=lambda i: -score[i])):
            answer[athlete] = medals[place] if place < 3 else str(place + 1)
        return answer
