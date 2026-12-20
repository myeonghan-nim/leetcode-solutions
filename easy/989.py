class Solution:
    def addToArrayForm(self, num: List[int], k: int) -> List[int]:
        # 끝자리부터 k를 더해 가며 k의 일의 자리를 결과에 남기고, 나머지는 받아올림으로 k에 남겨 다음 자리로 넘긴다
        # 시간 복잡도: O(max(n, log k))
        result = []
        i = len(num) - 1
        while i >= 0 or k:
            if i >= 0:
                k += num[i]
                i -= 1
            k, digit = divmod(k, 10)
            result.append(digit)
        return result[::-1]
