class Solution:
    def canThreePartsEqualSum(self, arr: List[int]) -> bool:
        # 앞에서부터 더하며 전체 합의 3분의 1에 닿을 때마다 한 조각으로 끊고, 세 조각 이상 끊기는지 확인한다
        # 시간 복잡도: O(n)
        total = sum(arr)
        if total % 3:
            return False
        target = total // 3
        parts = running = 0
        for num in arr:
            running += num
            if running == target:
                parts += 1
                running = 0
        return parts >= 3  # 세 번 넘게 끊겨도 세 번째 이후를 하나로 합치면 그 합은 전체에서 앞 두 조각을 뺀 target이다
