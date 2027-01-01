class Solution:
    def countValidPrefixes(self, s: str) -> int:
        # 0과 1을 번갈아 놓을 수 있으려면 두 글자의 수가 1 이하로 차이 나야 한다. 1은 더하고 0은 빼며 차이를 관리한다
        # 시간 복잡도: O(n)
        count = 0
        balance = 0
        for bit in s:
            balance += 1 if bit == "1" else -1
            if abs(balance) <= 1:
                count += 1
        return count
