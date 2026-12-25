class Solution:
    def maximumUnits(self, boxTypes: List[List[int]], truckSize: int) -> int:
        # 상자 수가 제한이므로 상자 하나에 든 단위가 많은 종류부터 트럭이 찰 때까지 싣는다
        # 시간 복잡도: O(n log n)
        total = 0
        for box_count, units in sorted(boxTypes, key=lambda box: -box[1]):
            loaded = min(box_count, truckSize)
            total += loaded * units
            truckSize -= loaded
            if truckSize == 0:
                break
        return total
