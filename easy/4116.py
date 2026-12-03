class Solution:
    def assignUmbrella(self, rain: List[int]) -> List[str]:
        # 지문대로 하루씩 시뮬레이션한다. 앨리스가 필요한 날은 그날 비가 오는 날이라 밥도 반드시 필요하므로, 경우는 '아무도 없음', '밥만', '둘 다' 셋뿐이다
        # 시간 복잡도: O(n)
        n = len(rain)
        alice_count = bob_count = 0
        answer = []
        for i, rains_today in enumerate(rain):
            if not rains_today:
                answer.append('None')
            elif i + 1 < n and rain[i + 1] and alice_count <= bob_count:
                alice_count += 1
                answer.append('Alice')
            else:
                bob_count += 1
                answer.append('Bob')
        return answer
