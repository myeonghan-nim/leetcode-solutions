class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        # 원형 배열을 두 번 이어 붙여 누적 합을 만들어 두면, k의 부호에 따라 정해지는 길이 |k|인 구간의 합을 뺄셈 한 번으로 구할 수 있다
        # 시간 복잡도: O(n)
        n = len(code)
        prefix = [0]
        for num in code + code:
            prefix.append(prefix[-1] + num)
        if k >= 0:
            return [prefix[i + k + 1] - prefix[i + 1] for i in range(n)]
        # 이전 구간이 음수 인덱스로 넘어가지 않도록 두 번째 복사본의 자리(i + n)를 기준으로 본다
        return [prefix[i + n] - prefix[i + n + k] for i in range(n)]
