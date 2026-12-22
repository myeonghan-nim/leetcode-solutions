class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        # 뒤에서부터 훑으며 지금까지 본 최댓값을 들고 가면, 각 자리의 답은 그 자리를 보기 직전의 최댓값이다
        # 시간 복잡도: O(n)
        max_right = -1
        for i in range(len(arr) - 1, -1, -1):
            arr[i], max_right = max_right, max(max_right, arr[i])
        return arr
