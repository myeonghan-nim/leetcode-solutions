class Solution:
    def trimMean(self, arr: list[int]) -> float:
        # 정렬한 뒤 양 끝에서 5%씩 잘라 내고 남은 수의 평균을 구한다
        # 시간 복잡도: O(n log n)
        arr.sort()
        trim = len(arr) // 20
        kept = arr[trim:-trim]
        return sum(kept) / len(kept)
