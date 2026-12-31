class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        # 사과는 낱개로 나눠 담을 수 있으므로 전체 개수만 중요하다. 큰 상자부터 골라 사과를 모두 담을 때까지 센다
        # 시간 복잡도: O(n + m log m)
        remaining = sum(apple)
        boxes = 0
        for size in sorted(capacity, reverse=True):
            if remaining <= 0:
                break
            remaining -= size
            boxes += 1
        return boxes
