class Solution:
    def fairCandySwap(self, aliceSizes: List[int], bobSizes: List[int]) -> List[int]:
        # 맞바꾼 뒤 합이 같아지려면 Bob이 주는 상자가 Alice가 주는 상자보다 두 합 차이의 절반만큼 커야 하므로, 그 짝을 집합에서 찾는다
        # 시간 복잡도: O(n + m)
        gap = (sum(bobSizes) - sum(aliceSizes)) // 2
        bob_set = set(bobSizes)
        for alice_box in aliceSizes:
            if alice_box + gap in bob_set:
                return [alice_box, alice_box + gap]
        return []
