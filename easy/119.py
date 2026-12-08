class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        # 이항계수 C(n, k) = C(n, k-1) * (n-k+1) / k 를 이용해 위의 행들을 만들지 않고 왼쪽부터 바로 계산한다
        # 시간 복잡도: O(rowIndex)
        row = [1]
        for k in range(1, rowIndex + 1):
            # 곱한 뒤에 나눠야 항상 나누어떨어진다
            row.append(row[-1] * (rowIndex - k + 1) // k)
        return row
