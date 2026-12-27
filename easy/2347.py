class Solution:
    def bestHand(self, ranks: List[int], suits: List[str]) -> str:
        # 무늬가 한 가지뿐이면 Flush다. 아니면 같은 숫자가 가장 많이 나온 횟수로 Three of a Kind, Pair, High Card를 가른다
        # 시간 복잡도: O(1)
        if len(set(suits)) == 1:
            return "Flush"
        max_count = max(Counter(ranks).values())
        if max_count >= 3:
            return "Three of a Kind"
        if max_count == 2:
            return "Pair"
        return "High Card"
