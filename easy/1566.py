class Solution:
    def containsPattern(self, arr: list[int], m: int, k: int) -> bool:
        # arr[i]와 arr[i + m]이 같은 자리가 연속으로 m * (k - 1)번 이어지면 길이 m인 패턴이 k번 반복된 것이다
        # 시간 복잡도: O(n)
        streak = 0
        for i in range(len(arr) - m):
            streak = streak + 1 if arr[i] == arr[i + m] else 0
            if streak == m * (k - 1):
                return True
        return False
